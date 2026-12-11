#!/usr/bin/env python3
"""voxcpm2-tts CLI: read text aloud on your own computer with OpenBMB's VoxCPM2 (audio.cpp + GGUF).

Subcommands
  doctor        Read-only check: system, tools, GPU, what is installed.
  setup         Show the install plan; with --yes, build audio.cpp and download the model.
  say           Read text with the model's default voice.
  design        Read text in a voice described in words (also dialects and emotions).
  clone         Read text in the voice of a reference recording.
  codex-rule    Print a Codex rule so the GPU works inside Codex.

Only the Python standard library is used here, so it runs with any python3 >= 3.9.
Generation runs the audio.cpp binary; ffmpeg post-processes the files.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import platform
import random
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SKILL = "voxcpm2-tts"
SKILL_VERSION = "0.2.0"
SKILL_DIR = Path(__file__).resolve().parent.parent
HOME = Path(os.environ.get("VOXCPM2_TTS_HOME", Path.home() / ".local/share/voxcpm2-tts")).expanduser()
AUDIOCPP = Path(os.environ.get("AUDIOCPP_HOME", HOME / "audio.cpp")).expanduser()
AUDIOCPP_REPO = os.environ.get("AUDIOCPP_REPO", "https://github.com/0xShug0/audio.cpp.git")
FAMILY = "voxcpm2"                      # model name inside audio.cpp
PACKAGE = "voxcpm2_q8_0"                # audio.cpp model package (Hugging Face audio-cpp/audio.cpp-gguf)
MODEL_GLOB = "VoxCPM2-GGUF/*.gguf"
MODEL_GB = 2.8
MODEL_ENV = "VOXCPM2_MODEL"
WHISPER_PY = Path(os.environ.get("WHISPER_PYTHON", HOME / "venv-whisper" / "bin" / "python")).expanduser()
WHISPER_MODEL = os.environ.get("WHISPER_MODEL", "large-v3")
BACKENDS = ("cuda", "vulkan", "metal", "cpu")
T2S_LANGS = ("zh", "yue")               # Chinese text is converted to Simplified before it is sent
# trim leading/trailing silence, 30 ms fade-out, -16 LUFS
AF = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
      "silenceremove=start_periods=1:start_threshold=-45dB,afade=t=in:d=0.03,areverse,"
      "loudnorm=I=-16:TP=-1.5:LRA=11")


# ---------------------------------------------------------------- helpers
def say(msg: str = "") -> None:
    print(msg, flush=True)


def run(cmd, **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, text=True, **kw)


def slugify(text: str, fallback: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:40].strip("-") or fallback


def detect_lang(text: str) -> str:
    if re.search(r"[぀-ヿ]", text):
        return "ja"
    if re.search(r"[가-힯]", text):
        return "ko"
    if re.search(r"[一-鿿]", text):
        return "zh"
    return "en"


def make_t2s():
    """Traditional -> Simplified Chinese converter (OpenCC module or command), or None."""
    try:
        import opencc  # type: ignore
        return opencc.OpenCC("t2s").convert
    except Exception:
        pass
    if shutil.which("opencc"):
        return lambda s: run(["opencc", "-c", "t2s"], input=s, capture_output=True, check=True).stdout.rstrip("\n")
    return None


def opencc_available() -> bool:
    return make_t2s() is not None


# ---------------------------------------------------------------- what is installed
def is_mac() -> bool:
    return platform.system() == "Darwin"


def default_backend() -> str:
    return "metal" if is_mac() else "vulkan"


def build_dir(backend: str) -> Path:
    """Where audio.cpp's build script puts a release build (build_metal.sh on macOS, build_linux.sh otherwise)."""
    return AUDIOCPP / "build" / (f"macos-{backend}-release" if backend == "metal" else f"linux-{backend}-release")


def brew_cli() -> Path | None:
    """audiocpp_cli from Homebrew (brew install audio-cpp; full model set, Metal), macOS only."""
    w = shutil.which("audiocpp_cli") if is_mac() else None
    return Path(w) if w else None


def builds() -> dict:
    """{backend: path to audiocpp_cli} for every audio.cpp build found."""
    found = {}
    if os.environ.get("AUDIOCPP_CLI"):
        found[os.environ.get("AUDIOCPP_BACKEND", default_backend())] = Path(os.environ["AUDIOCPP_CLI"])
    for b in BACKENDS:
        p = build_dir(b) / "bin/audiocpp_cli"
        if p.exists() and b not in found:
            found[b] = p
    if "metal" not in found and brew_cli():
        found["metal"] = brew_cli()
    return found


def has_model(backend: str, cli: Path) -> bool:
    """True if the build has VoxCPM2 compiled in. Binaries from outside the checkout (AUDIOCPP_CLI, Homebrew) are trusted."""
    return FAMILY in compiled_models(backend) or cli != build_dir(backend) / "bin/audiocpp_cli"


def compiled_models(backend: str) -> list[str]:
    cache = build_dir(backend) / "CMakeCache.txt"
    try:
        for line in cache.read_text(errors="ignore").splitlines():
            if line.startswith("AUDIOCPP_MODELS:"):
                return [m for m in re.split(r"[;,\s]+", line.split("=", 1)[1]) if m]
    except OSError:
        pass
    return []


def find_model() -> Path | None:
    if os.environ.get(MODEL_ENV):
        return Path(os.environ[MODEL_ENV]).expanduser()
    g = sorted((AUDIOCPP / "models").glob(MODEL_GLOB))
    return g[0] if g else None


def pick_backend(requested: str | None) -> tuple[str, Path] | None:
    b = builds()
    if requested:
        return (requested, b[requested]) if requested in b else None
    for name in BACKENDS:
        if name in b:
            return name, b[name]
    return None


def detect() -> dict:
    info: dict = {"os": platform.system(), "arch": platform.machine(), "python": platform.python_version()}
    mac = info["os"] == "Darwin"
    info["ram_gb"] = ram_gb(mac)
    probe = HOME if HOME.exists() else Path.home()
    info["disk_free_gb"] = round(shutil.disk_usage(probe).free / 1e9, 1)
    tools = ("git", "cmake", "ffmpeg", "xcrun") if mac else ("git", "cmake", "ffmpeg", "glslc", "nvcc")
    info["tools"] = {t: bool(shutil.which(t)) for t in tools}
    info["tools"]["opencc"] = opencc_available()
    info["vulkan_headers"] = Path("/usr/include/vulkan/vulkan.h").exists() or bool(os.environ.get("VULKAN_SDK"))
    gpus = []
    if mac:
        gpus.append("apple" if info["arch"] == "arm64" else "metal")
        info["homebrew_cli"] = str(brew_cli()) if brew_cli() else None
    elif shutil.which("nvidia-smi") and run(["nvidia-smi", "-L"], capture_output=True).returncode == 0:
        gpus.append("nvidia")
    if info["os"] == "Linux":
        vendors = {"0x8086": "intel", "0x1002": "amd", "0x10de": "nvidia"}
        for v in Path("/sys/class/drm").glob("card*/device/vendor"):
            name = vendors.get(v.read_text().strip())
            if name and name not in gpus:
                gpus.append(name)
    info["gpus"] = gpus
    if mac:
        info["recommended"] = "metal"
        info["why"] = ("macOS: audio.cpp runs on the GPU with Metal (Apple Silicon or Intel)."
                       + (" Homebrew audiocpp_cli found; setup reuses it." if info["homebrew_cli"] else ""))
    elif info["os"] != "Linux":
        info["recommended"] = "none"
        info["why"] = ("Setup builds audio.cpp with its Linux build script. On Windows, install WSL2 (Ubuntu) and run "
                       "Claude Code or Codex inside Ubuntu.")
    elif "nvidia" in gpus and info["tools"]["nvcc"]:
        info["recommended"] = "cuda"
        info["why"] = "NVIDIA GPU and CUDA Toolkit found."
    elif gpus:
        info["recommended"] = "vulkan"
        info["why"] = f"GPU found ({', '.join(gpus)}). Vulkan runs on Intel and AMD integrated or dedicated GPUs."
    else:
        info["recommended"] = "cpu"
        info["why"] = "No GPU found."
    return info


def ram_gb(mac: bool) -> float | None:
    try:
        return round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1)
    except (ValueError, OSError, AttributeError):
        pass
    if mac:
        r = run(["sysctl", "-n", "hw.memsize"], capture_output=True)
        if r.returncode == 0 and r.stdout.strip().isdigit():
            return round(int(r.stdout) / 1e9, 1)
    return None


def installed() -> dict:
    b = builds()
    m = find_model()
    return {"audiocpp": str(AUDIOCPP), "audiocpp_present": (AUDIOCPP / ".git").exists() or bool(b),
            "builds": {k: {"cli": str(v), "has_model": has_model(k, v)}
                       for k, v in b.items()},
            "model": str(m) if m and m.exists() else None, "whisper": WHISPER_PY.exists()}


# ---------------------------------------------------------------- doctor
def cmd_doctor(a) -> int:
    info, inst = detect(), installed()
    if a.json:
        print(json.dumps({"skill_version": SKILL_VERSION, "home": str(HOME), "system": info, "installed": inst}, indent=2))
        return 0
    say(f"{SKILL} {SKILL_VERSION}")
    say(f"System     {info['os']} {info['arch']}, RAM {info['ram_gb']} GB, free disk {info['disk_free_gb']} GB")
    say(f"GPU        {', '.join(info['gpus']) or 'none detected'}")
    say("Tools      " + ", ".join(f"{k} {'yes' if v else 'MISSING'}" for k, v in info["tools"].items()))
    say(f"Runtime    {HOME}")
    say(f"audio.cpp  {inst['audiocpp']} ({'present' if inst['audiocpp_present'] else 'not installed'})")
    for k, v in inst["builds"].items():
        say(f"Build      {k}: {v['cli']} ({FAMILY} {'compiled in' if v['has_model'] else 'NOT compiled in'})")
    say(f"Model      {inst['model'] or 'not downloaded'}")
    say(f"Whisper    {'ready (' + str(WHISPER_PY) + ')' if inst['whisper'] else 'not installed (optional, for --verify)'}")
    ready = inst["model"] and any(v["has_model"] for v in inst["builds"].values()) and info["tools"]["ffmpeg"]
    if ready:
        say("Status     ready to generate")
    else:
        say(f"Status     not ready. Suggested backend {info['recommended']}: {info['why']} Run setup.")
    if not info["tools"]["opencc"]:
        say("Note       OpenCC is missing: Chinese text cannot be converted to Simplified (pip install opencc, "
            + ("or brew install opencc)." if info["os"] == "Darwin" else "or the opencc package of your distribution)."))
    return 0


# ---------------------------------------------------------------- setup
def plan(backend: str, with_whisper: bool) -> dict:
    info = detect()
    p = {"backend": backend, "home": str(HOME), "audiocpp": str(AUDIOCPP), "steps": [], "downloads": [], "notes": [],
         "missing": []}
    cli = builds().get(backend)
    must_build = not (cli and cli.exists() and has_model(backend, cli))
    need = ["ffmpeg"] + (["git"] if not (AUDIOCPP / ".git").exists() else [])
    if must_build:
        need += ["git", "cmake"] + (["glslc"] if backend == "vulkan" else []) + (["nvcc"] if backend == "cuda" else [])
    p["missing"] = sorted({t for t in need if not info["tools"].get(t)})
    if must_build and backend == "metal" and not info["tools"].get("xcrun"):
        p["missing"].append("Xcode Command Line Tools (xcode-select --install)")
    if must_build and backend == "vulkan" and not info["vulkan_headers"]:
        p["missing"].append("Vulkan headers (vulkan-headers / libvulkan-dev, or set VULKAN_SDK)")
    if not info["tools"]["opencc"]:
        how = "brew install opencc" if backend == "metal" else "your distribution's opencc package"
        p["notes"].append(f"OpenCC is missing: install it (pip install opencc, or {how}) "
                          "so Chinese text can be converted to Simplified.")
    if (AUDIOCPP / ".git").exists():
        p["steps"].append(f"reuse the audio.cpp checkout in {AUDIOCPP}")
    else:
        p["steps"].append(f"git clone {AUDIOCPP_REPO} -> {AUDIOCPP}")
        p["downloads"].append({"what": "audio.cpp source", "approx_gb": 0.1})
    if not must_build:
        p["steps"].append(f"reuse the {backend} build ({FAMILY} already compiled in): {cli}")
    else:
        models = build_model_list(backend)
        script = "scripts/build_metal.sh" if backend == "metal" else "scripts/build_linux.sh"
        p["steps"].append(f"build audiocpp_cli for {backend} with {script}, models: {','.join(models)} (a few minutes)")
    if find_model():
        p["steps"].append(f"reuse the model {find_model()}")
    else:
        p["steps"].append(f"download model package {PACKAGE} into {AUDIOCPP / 'models'}")
        p["downloads"].append({"what": f"VoxCPM2 Q8 GGUF ({PACKAGE}, Hugging Face audio-cpp/audio.cpp-gguf)",
                               "approx_gb": MODEL_GB})
    if with_whisper:
        if WHISPER_PY.exists():
            p["steps"].append(f"reuse the Whisper environment {WHISPER_PY}")
        else:
            p["steps"].append(f"create {HOME / 'venv-whisper'} with faster-whisper, av<16, opencc, pypinyin")
            p["downloads"].append({"what": "Python packages for faster-whisper", "approx_gb": 0.3})
            p["downloads"].append({"what": f"Whisper {WHISPER_MODEL} model (Hugging Face cache)", "approx_gb": 3.1})
    if backend == "cuda":
        p["notes"].append("The build uses the CUDA Toolkit (nvcc).")
    if backend == "vulkan":
        p["notes"].append("The build passes --backend vulkan explicitly, so a CUDA install on the same machine is ignored.")
    if backend == "metal" and must_build:
        p["notes"].append("Instead of building, you can install audio.cpp with Homebrew (brew tap 0xShug0/audio-cpp && "
                          "brew trust 0xShug0/audio-cpp && brew install audio-cpp); setup then reuses that audiocpp_cli.")
    if backend == "metal" and not info["tools"]["ffmpeg"]:
        p["notes"].append("Install ffmpeg with: brew install ffmpeg")
    p["writes"] = [str(HOME)] + ([str(AUDIOCPP)] if must_build or not find_model() else [])
    if with_whisper and not WHISPER_PY.exists():
        p["writes"].append(str(Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface"))))
    return p


def build_model_list(backend: str) -> list[str]:
    """Keep the models an existing build already has (several TTS skills can share one audio.cpp)."""
    models = [FAMILY]
    for m in compiled_models(backend):
        if m not in models:
            models.append(m)
    return models


def print_plan(p: dict) -> None:
    say(f"Setup plan  backend={p['backend']}")
    say("Will write to:")
    for w in p["writes"]:
        say(f"  {w}")
    say("Steps:")
    for s in p["steps"]:
        say(f"  - {s}")
    say("Downloads:" if p["downloads"] else "Downloads: none")
    for d in p["downloads"]:
        say(f"  - {d['what']} (~{d['approx_gb']} GB)")
    if p["missing"]:
        say("Missing tools (install these first): " + ", ".join(p["missing"]))
    for n in p["notes"]:
        say(f"Note: {n}")


def build_env() -> dict:
    env = dict(os.environ)
    sdk = env.get("VULKAN_SDK")
    if sdk:
        env["CPATH"] = f"{sdk}/include" + (":" + env["CPATH"] if env.get("CPATH") else "")
        env["LIBRARY_PATH"] = f"{sdk}/lib" + (":" + env["LIBRARY_PATH"] if env.get("LIBRARY_PATH") else "")
        env["PATH"] = f"{sdk}/bin:" + env.get("PATH", "")
    return env


def setup_audiocpp(backend: str) -> None:
    if not (AUDIOCPP / ".git").exists():
        AUDIOCPP.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "clone", "--depth", "1", AUDIOCPP_REPO, str(AUDIOCPP)], check=True)
    cli = builds().get(backend)
    if not (cli and cli.exists() and has_model(backend, cli)):
        models = ",".join(build_model_list(backend))
        say(f"Building audiocpp_cli ({backend}, models {models}) ...")
        if backend == "metal":
            argv = ["./scripts/build_metal.sh", "--deployment-build"]
        else:
            argv = ["./scripts/build_linux.sh", "--backend", backend]
        r = run([*argv, "--model-set", "custom", "--models", models, "--target", "audiocpp_cli"],
                cwd=AUDIOCPP, env=build_env())
        if r.returncode != 0:
            raise SystemExit("audio.cpp build failed (see output above)")
    if not find_model():
        say(f"Downloading {PACKAGE} ...")
        r = run([sys.executable, "tools/model_manager_v2.py", "install", PACKAGE, "--models-root", "models"], cwd=AUDIOCPP)
        if r.returncode != 0 or not find_model():
            raise SystemExit("model download failed (see output above); run setup again to resume")


def setup_whisper() -> None:
    if WHISPER_PY.exists():
        return
    venv = HOME / "venv-whisper"
    run([sys.executable, "-m", "venv", str(venv)], check=True)
    # faster-whisper 1.2 does not work with PyAV 16 or newer (open() rejects metadata_errors)
    run([str(venv / "bin/pip"), "install", "-q", "faster-whisper", "av<16", "opencc", "pypinyin"], check=True)
    run([str(venv / "bin/python"), "-c",
         f"from faster_whisper import WhisperModel; WhisperModel('{WHISPER_MODEL}', device='cpu', compute_type='int8')"],
        check=True)


def cmd_setup(a) -> int:
    info = detect()
    backend = info["recommended"] if a.backend == "auto" else a.backend
    if backend == "none":
        raise SystemExit(info["why"])
    if (backend == "metal") != (info["os"] == "Darwin"):
        raise SystemExit("Metal is the macOS backend: use --backend auto or metal on macOS, and cuda, vulkan or cpu on Linux.")
    p = plan(backend, a.with_whisper)
    if a.json and not a.yes:
        print(json.dumps(p, indent=2))
        return 0
    print_plan(p)
    if not a.yes:
        say("\nNothing was changed. Re-run with --yes to install.")
        return 0
    if p["missing"]:
        raise SystemExit("Install the missing tools first: " + ", ".join(p["missing"]))
    HOME.mkdir(parents=True, exist_ok=True)
    setup_audiocpp(backend)
    if a.with_whisper:
        setup_whisper()
    cli = builds().get(backend)
    out = run([str(cli), "--version"], capture_output=True).stdout if cli else ""
    say(out.strip())
    say(f"\nReady. {FAMILY} on {backend}: {cli}")
    return 0


# ---------------------------------------------------------------- generation
def read_text(a) -> str:
    if a.text_file:
        return Path(a.text_file).read_text(encoding="utf-8").strip()
    return (a.text or "").strip()


def load_jobs(a, name: str) -> list[dict]:
    if a.jobs:
        jobs = json.loads(Path(a.jobs).read_text(encoding="utf-8"))
        if not isinstance(jobs, list) or not jobs:
            raise SystemExit("--jobs must be a JSON array of {\"id\": ..., \"text\": ...}")
        out = []
        for i, j in enumerate(jobs, 1):
            if not str(j.get("text", "")).strip():
                raise SystemExit(f"job {i} has no text")
            out.append({**j, "id": slugify(str(j.get("id") or ""), f"line-{i:02d}")})
        return out
    text = read_text(a)
    if not text:
        raise SystemExit("Text is required (--text, --text-file or --jobs)")
    return [{"id": name, "text": text}]


def prep_ref(src: str, work: Path) -> str:
    if not Path(src).exists():
        raise SystemExit(f"reference recording not found: {src}")
    dst = work / "ref.wav"
    r = run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"could not read the reference recording: {r.stderr[-400:]}")
    return str(dst)


def requests_for(cmd: str, jobs: list[dict], a, t2s, ref: str | None) -> list[dict]:
    """Group the lines into audio.cpp calls. Each group: {label, args, jobs: [(job, sent_text)]}."""
    conv = t2s or (lambda s: s)

    def body(j):
        lang = j.get("lang") or a.lang or detect_lang(j["text"])
        t = " ".join(j["text"].split())
        return conv(t) if lang in T2S_LANGS and not a.keep_traditional else t, lang

    def paren(desc):
        d = desc.strip().strip("()（）")
        return f"({conv(d) if not a.keep_traditional else d})"

    groups: dict = {}

    def add(key, label, args, job, sent):
        g = groups.setdefault(key, {"label": label, "args": args, "jobs": []})
        g["jobs"].append((job, sent))

    for j in jobs:
        text, lang = body(j)
        j["lang"] = lang
        if cmd == "say":
            add("say", "default voice", [], j, text)
        elif cmd == "design":
            desc = j.get("voice") or j.get("instruct") or a.voice
            if not desc:
                raise SystemExit(f"{j['id']}: design needs a voice description (--voice)")
            j["voice"] = desc
            add("design", "voice design", [], j, paren(desc) + text)
        else:  # clone
            style = j.get("style") or j.get("instruct") or a.style
            if style:
                # emotion with a cloned voice: controllable clone, no transcript, style in parentheses
                j["style"] = style
                add("clone-style", "controllable clone + style", ["--voice-ref", ref], j, paren(style) + text)
            elif a.ref_text:
                # --reference-text alone does not switch on ultimate clone; it silently falls back without this option
                ref_text = conv(a.ref_text.strip()) if not a.keep_traditional else a.ref_text.strip()
                add("clone-ultimate", "ultimate clone (reference + transcript)",
                    ["--voice-ref", ref, "--reference-text", ref_text, "--request-option", "ultimate_clone=true"], j, text)
            else:
                add("clone", "controllable clone (reference only)", ["--voice-ref", ref], j, text)
    return list(groups.values())


def gpu_hint(err: str, backend: str) -> str:
    if backend != "cpu" and re.search(r"vulkan|vk_|no (gpu|device)|cuda|metal", err, re.I):
        return ("GPU_NOT_VISIBLE: audio.cpp could not use the GPU. If an agent sandbox runs this command (common in "
                "Codex), it hides the GPU: run the same command outside the sandbox, or see `codex-rule`.")
    return ""


def ff(args: list[str]) -> bool:
    return run(["ffmpeg", "-loglevel", "error", "-y", *args], capture_output=True).returncode == 0


def sample_rate(path: Path) -> str:
    r = run(["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", str(path)],
            capture_output=True)
    return (r.stdout.split() or ["48000"])[0]


def audio_secs(path: Path) -> float | None:
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
            capture_output=True)
    try:
        return round(float(r.stdout.strip()), 2)
    except ValueError:
        return None


def too_long(text: str, secs: float | None) -> bool:
    """A take far longer than the line needs is usually broken (noise or a long laugh after the words)."""
    if not secs:
        return False
    t = re.sub(r"\[[A-Za-z_ ]+\]", " ", text)
    cjk = len(re.findall(r"[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]", t))
    rest = re.sub(r"[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af\s]", "", t)
    words = max(len(re.findall(r"[^\W_]+", re.sub(r"[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]", " ", t))), len(rest) / 6)
    return secs > 2 * (1.0 + 0.3 * cjk + 0.45 * words) + 1.0


def post(raw: Path, outdir: Path, stem: str, a) -> dict:
    files = {"raw_wav": str(raw.relative_to(outdir))}
    if a.no_post or not shutil.which("ffmpeg"):
        return files
    sr = sample_rate(raw)  # loudnorm raises the rate to 192 kHz; -ar puts the original rate back
    wav = outdir / f"{stem}.wav"
    if not ff(["-i", str(raw), "-af", AF, "-ar", sr, str(wav)]):
        return files
    files["wav"] = wav.name
    for fmt in a.formats:
        out = outdir / f"{stem}.{fmt}"
        codec = ["-c:a", "libmp3lame", "-b:a", "160k"] if fmt == "mp3" else ["-c:a", "libvorbis", "-q:a", "6"]
        if ff(["-i", str(wav), *codec, str(out)]):
            files[fmt] = out.name
    return files


def verify(items: list[dict], outdir: Path) -> None:
    """Transcribe each file back with Whisper and store the error rate (0 = every word right)."""
    todo = [it for it in items if it["ok"]]
    if not WHISPER_PY.exists():
        say("  verify skipped: Whisper is not installed (setup --with-whisper, or set WHISPER_PYTHON)")
        return
    payload = {"model": WHISPER_MODEL, "items": [
        {"file": str(outdir / (it["files"].get("wav") or it["files"]["raw_wav"])), "text": it["text"],
         "lang": it["lang"]} for it in todo]}
    say(f"Verifying {len(todo)} file(s) with Whisper {WHISPER_MODEL} ...")
    r = run([str(WHISPER_PY), str(SKILL_DIR / "scripts" / "verify_worker.py")], input=json.dumps(payload),
            capture_output=True, env={**os.environ, "HF_HUB_OFFLINE": "1"})
    res = {}
    for line in r.stdout.splitlines():
        try:
            ev = json.loads(line)
            res[ev["file"]] = ev
        except ValueError:
            continue
    if r.returncode != 0 and not res:
        say("  verify failed: " + r.stderr[-600:])
        return
    for it, job in zip(todo, payload["items"]):
        ev = res.get(job["file"])
        if ev:
            it["verify"] = {"heard": ev["heard"], "error_rate": ev["error_rate"]}


def preview_page(outdir: Path, m: dict) -> None:
    rows = []
    for it in m["items"]:
        if not it["ok"]:
            continue
        src = it["files"].get("mp3") or it["files"].get("wav") or it["files"]["raw_wav"]
        v = it.get("verify")
        vt = "" if not v else ("all words right" if v["error_rate"] == 0 else f"error {v['error_rate']:.0%}: {v['heard']}")
        if it.get("check_length"):
            vt = (vt + " · " if vt else "") + f"long ({it['audio_secs']} s): listen"
        rows.append(f"<tr><td>{html.escape(it['id'])}</td><td>seed {it['seed']}</td><td>{html.escape(it['text'])}</td>"
                    f"<td><audio controls preload=none src=\"{html.escape(src)}\"></audio></td>"
                    f"<td>{html.escape(vt)}</td></tr>")
    voice = m["settings"].get("voice") or m["settings"].get("reference") or "default voice"
    page = (f"<!doctype html><meta charset=utf-8><title>{html.escape(m['name'])}</title>"
            "<style>body{font:15px system-ui;max-width:1000px;margin:2em auto;padding:0 1em}td{padding:6px 10px;"
            "vertical-align:middle;border-bottom:1px solid #eee}</style>"
            f"<h1>{html.escape(m['name'])}</h1>"
            f"<p>{html.escape(m['subcommand'])} · {html.escape(voice)} · model {html.escape(m['model'])} · "
            f"backend {html.escape(m['backend'])}</p>"
            "<table><tr><th>line</th><th>take</th><th>text</th><th></th><th>check</th></tr>"
            f"{''.join(rows)}</table>"
            "<p><small>Generated locally with VoxCPM2 (Apache-2.0). Sharing this page also shares the text.</small></p>")
    (outdir / "index.html").write_text(page, encoding="utf-8")


def cmd_generate(a) -> int:
    cmd = a.cmd
    if not 1 <= a.n <= 10:
        raise SystemExit("--n must be between 1 and 10")
    if cmd == "clone" and not a.ref:
        raise SystemExit("clone needs a reference recording (--ref)")
    if a.ref_text and cmd != "clone":
        raise SystemExit("--ref-text only works with clone")
    first = (read_text(a) if not a.jobs else "") or cmd
    name = slugify(a.name or first, cmd)
    jobs = load_jobs(a, name)
    t2s = None if a.keep_traditional else make_t2s()
    needs_t2s = any((j.get("lang") or a.lang or detect_lang(j["text"])) in T2S_LANGS for j in jobs)
    if needs_t2s and not t2s and not a.keep_traditional:
        raise SystemExit("OpenCC is required to convert Chinese text to Simplified: pip install opencc, or install "
                         "your distribution's opencc package (Traditional input is misread).")

    picked = pick_backend(a.backend)
    model = find_model()
    if not a.dry_run:
        if not picked:
            raise SystemExit("audio.cpp is not built" + (f" for {a.backend}" if a.backend else "") + ". Run: setup")
        if not model or not model.exists():
            raise SystemExit(f"The VoxCPM2 model is not downloaded. Run: setup (or set {MODEL_ENV})")
        if not shutil.which("ffmpeg"):
            say("Note: ffmpeg not found, keeping raw WAV files only.")
    backend, cli = picked if picked else (a.backend or default_backend(), Path("audiocpp_cli"))
    model = model or Path(MODEL_GLOB)

    seeds = [a.seed + i for i in range(a.n)] if a.seed is not None else random.sample(range(1, 2**31 - 1), a.n)
    work = Path(tempfile.mkdtemp(prefix=f"{SKILL}-"))
    try:
        ref = (a.ref if a.dry_run else prep_ref(a.ref, work)) if a.ref else None
        groups = requests_for(cmd, jobs, a, t2s, ref)
        base = Path(a.out_dir or f"{SKILL}-output").resolve()
        outdir = base / f"{dt.datetime.now():%Y%m%d-%H%M%S}-{name}"
        while outdir.exists():
            outdir = outdir.with_name(outdir.name + "-x")
        extra = shlex.split(a.extra) if a.extra else []
        items, timings = [], []
        if not a.dry_run:
            (outdir / "raw").mkdir(parents=True)
        say(f"{'Dry run: ' if a.dry_run else ''}{len(jobs)} line(s) x {a.n} take(s), {cmd} on {backend}")
        for seed in seeds:
            for gi, g in enumerate(groups):
                gdir = work / f"s{seed}-{gi}"
                gdir.mkdir()
                lines = gdir / "lines.txt"
                lines.write_text("\n".join(s for _, s in g["jobs"]) + "\n", encoding="utf-8")
                argv = [str(cli), "--task", "tts", "--family", FAMILY, "--backend", backend, "--mode", "offline",
                        "--model", str(model), "--batch-text-file", str(lines), "--out-dir", str(gdir / "out"),
                        "--seed", str(seed), "--threads", str(a.threads), *g["args"], *extra]
                if a.dry_run:
                    say("$ " + shlex.join(argv))
                    for _, s in g["jobs"]:
                        say(f"    {s}")
                    continue
                t = time.time()
                r = run(argv, capture_output=True, stdin=subprocess.DEVNULL)
                secs = round(time.time() - t, 1)
                timings.append({"seed": seed, "mode": g["label"], "lines": len(g["jobs"]), "secs_with_model_load": secs})
                err = "" if r.returncode == 0 else (r.stderr or r.stdout)[-1200:]
                hint = gpu_hint(err, backend) if err else ""
                if hint:
                    say("  " + hint)
                for n, (j, sent) in enumerate(g["jobs"], 1):
                    src = gdir / "out" / f"line_{n}.wav"
                    stem = f"{j['id']}-seed{seed}"
                    it = {"id": j["id"], "text": j["text"], "sent_text": sent, "lang": j["lang"], "seed": seed,
                          "mode": g["label"], **({"voice": j["voice"]} if j.get("voice") else {}),
                          **({"style": j["style"]} if j.get("style") else {})}
                    if src.exists():
                        raw = outdir / "raw" / f"{stem}.wav"
                        shutil.copyfile(src, raw)
                        it.update(ok=True, files=post(raw, outdir, stem, a))
                        it["audio_secs"] = audio_secs(outdir / (it["files"].get("wav") or it["files"]["raw_wav"]))
                        if too_long(j["text"], it["audio_secs"]):
                            it["check_length"] = True
                    else:
                        it.update(ok=False, error=(hint + " " + err).strip() or "no output file")
                    items.append(it)
                say(f"  seed {seed} [{g['label']}]: {sum(1 for x in items[-len(g['jobs']):] if x['ok'])}/{len(g['jobs'])} "
                    f"done ({secs} s incl. model load)")
        if a.dry_run:
            say("Dry run: nothing was generated.")
            return 0
        if a.verify:
            verify(items, outdir)
        settings = {"lang": a.lang or "auto", "voice": a.voice if cmd == "design" else None,
                    "reference": a.ref, "reference_transcript": bool(a.ref_text), "style": a.style,
                    "simplified_chinese": not a.keep_traditional}
        manifest = {"skill": SKILL, "skill_version": SKILL_VERSION, "created": dt.datetime.now().isoformat(timespec="seconds"),
                    "name": name, "subcommand": cmd, "model": model.name, "family": FAMILY, "backend": backend,
                    "request": a.request or "", "seeds": seeds, "settings": {k: v for k, v in settings.items() if v is not None},
                    "post": {"enabled": not a.no_post and bool(shutil.which("ffmpeg")), "filter": AF, "formats": a.formats},
                    "timings": timings, "items": items}
        (outdir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        ok = [i for i in items if i["ok"]]
        if ok:
            preview_page(outdir, manifest)
        say(f"\n{len(ok)}/{len(items)} done -> {outdir}")
        for i in items:
            v = i.get("verify")
            vt = "" if not v else ("  [all words right]" if v["error_rate"] == 0 else f"  [error {v['error_rate']:.0%}: heard \"{v['heard']}\"]")
            if i.get("check_length"):
                vt += f"  [LONG: {i['audio_secs']} s for this line, listen and regenerate if broken]"
            say(f"  {i['id']} seed {i['seed']}: " + (", ".join(x for k, x in i["files"].items() if k != "raw_wav") or i["files"]["raw_wav"]
                                                    if i["ok"] else "FAILED " + i.get("error", "")[:300]) + vt)
        if ok:
            say(f"  preview: {outdir / 'index.html'}")
        return 0 if len(ok) == len(items) else 1
    finally:
        shutil.rmtree(work, ignore_errors=True)


# ---------------------------------------------------------------- codex rule
def cmd_codex_rule(a) -> int:
    """Print a Codex rule that lets this script run outside the sandbox (needed for the GPU). Writes nothing."""
    script = Path(__file__)
    say(f"# Save as ~/.codex/rules/{SKILL}.rules, then restart Codex.")
    say("# Lets Codex run this script outside its sandbox without asking, so audio.cpp can use the GPU.")
    for pth in sorted({str(script.resolve()), str(script.absolute())}):
        say("prefix_rule(")
        say(f'    pattern = ["python3", "{pth}"],')
        say('    decision = "allow",')
        say(f'    justification = "{SKILL} needs the GPU, which the Codex sandbox hides",')
        say(")")
    return 0


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(prog="voxcpm2_tts.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("doctor", help="read-only system check")
    d.add_argument("--json", action="store_true")

    s = sub.add_parser("setup", help="show install plan; --yes to install")
    s.add_argument("--backend", choices=["auto", *BACKENDS], default="auto")
    s.add_argument("--with-whisper", action="store_true", help="also install faster-whisper for --verify")
    s.add_argument("--yes", action="store_true", help="actually install")
    s.add_argument("--json", action="store_true")

    sub.add_parser("codex-rule", help="print a Codex rule so the GPU works inside Codex")

    helps = {"say": "read text with the default voice", "design": "read text in a voice described in words",
             "clone": "read text in the voice of a reference recording"}
    for name, h in helps.items():
        g = sub.add_parser(name, help=h)
        g.set_defaults(voice=None, ref=None, ref_text=None, style=None)
        g.add_argument("--text", help="the line to read")
        g.add_argument("--text-file", help="file with the line to read (safer for quotes)")
        g.add_argument("--jobs", help='JSON array: [{"id": "intro-01", "text": "...", "lang": "zh"}]')
        if name == "design":
            g.add_argument("--voice", help='voice description, e.g. "young woman, cheerful, slightly fast", or a dialect')
        if name == "clone":
            g.add_argument("--ref", help="reference recording (wav, mp3 or m4a; 3-10 s, one speaker)")
            g.add_argument("--ref-text", help="exact transcript of the reference (ultimate clone, closest match)")
            g.add_argument("--style", help='emotion or speaking style, e.g. "happy, excited tone" (drops the transcript)')
        g.add_argument("--lang", help="language code; default: detected (zh, ja, ko, else en). zh and yue are sent as Simplified")
        g.add_argument("--n", type=int, default=1, help="takes per line, 1-10 (default 1)")
        g.add_argument("--seed", type=int, help="first seed; other takes count up from it (default random)")
        g.add_argument("--name", help="short name for the folder and files")
        g.add_argument("--request", help="the user's original wording, saved in the manifest")
        g.add_argument("--out-dir", help=f"parent folder (default ./{SKILL}-output)")
        g.add_argument("--formats", type=lambda v: [x for x in v.split(",") if x in ("mp3", "ogg")], default=["mp3"],
                       help="formats besides WAV: mp3, ogg (default mp3)")
        g.add_argument("--no-post", action="store_true", help="keep raw model output only")
        g.add_argument("--verify", action="store_true", help="transcribe back with Whisper and report the error rate")
        g.add_argument("--backend", choices=BACKENDS, help="audio.cpp build to use (default: the one installed)")
        g.add_argument("--threads", type=int, default=min(os.cpu_count() or 4, 6))
        g.add_argument("--keep-traditional", action="store_true", help="do not convert Chinese to Simplified (misreads words)")
        g.add_argument("--extra", help='extra audiocpp_cli options as one string, e.g. "--num-inference-steps 10"')
        g.add_argument("--dry-run", action="store_true", help="print the audio.cpp commands and the text sent; generate nothing")

    a = ap.parse_args()
    if a.cmd == "doctor":
        return cmd_doctor(a)
    if a.cmd == "setup":
        return cmd_setup(a)
    if a.cmd == "codex-rule":
        return cmd_codex_rule(a)
    return cmd_generate(a)


if __name__ == "__main__":
    sys.exit(main())
