"""Runs inside the Whisper environment (faster-whisper). Transcribes each file and compares it with the text.

stdin : {"model": "large-v3", "items": [{"file": "/abs/a.wav", "text": "...", "lang": "zh"}, ...]}
stdout: one JSON line per file: {"file": ..., "heard": ..., "error_rate": 0.0}

The error rate counts Chinese as toneless pinyin when pypinyin is installed (homophones are not errors) and
other languages as words; 0 means every word is right. Whisper often "hears" a misread polyphonic character
as the right one and does not judge tone, so a person still has to listen.
"""
import json
import re
import sys

try:
    from opencc import OpenCC
    t2s = OpenCC("t2s").convert
except Exception:
    def t2s(s):
        return s
try:
    from pypinyin import lazy_pinyin
except Exception:
    lazy_pinyin = None


def tokens(s):
    s = t2s(s).lower().replace("著", "着")  # OpenCC t2s keeps 著, Whisper writes 着
    s = re.sub(r"\[[a-z_ ]+\]", " ", s)    # non-verbal tags such as [laughter]
    out = []
    for m in re.finditer(r"[一-鿿]+|[a-z0-9']+|[^\W\d_]+", s):
        w = m.group()
        if re.match(r"[一-鿿]", w):
            out += lazy_pinyin(w) if lazy_pinyin else list(w)
        else:
            out.append(w)
    return out


def err_rate(ref, hyp):
    r, h = tokens(ref), tokens(hyp)
    d = list(range(len(h) + 1))
    for i, a in enumerate(r, 1):
        p, d[0] = d[0], i
        for j, b in enumerate(h, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a != b))
    return d[-1] / max(len(r), 1)


def main():
    req = json.load(sys.stdin)
    from faster_whisper import WhisperModel
    m = WhisperModel(req.get("model", "large-v3"), device="cpu", compute_type="int8")
    for it in req["items"]:
        lang = it.get("lang") or None
        lang = "zh" if lang == "yue" else lang
        segs, _ = m.transcribe(it["file"], language=lang, beam_size=5)
        heard = "".join(s.text for s in segs).strip()
        print(json.dumps({"file": it["file"], "heard": heard, "error_rate": round(err_rate(it["text"], heard), 3)},
                         ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
