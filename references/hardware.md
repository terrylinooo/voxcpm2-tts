# Hardware and setup

| Backend | Hardware | Build requirements |
|---|---|---|
| `vulkan` | Intel or AMD GPU, integrated or dedicated | `glslc` (shaderc) and Vulkan headers, or the LunarG SDK |
| `cuda` | NVIDIA GPU | CUDA Toolkit (`nvcc`) |
| `metal` | Mac with Apple Silicon or Intel | Xcode Command Line Tools and CMake |
| `cpu` | x86-64 Linux CPU | No GPU toolchain |

`setup --backend auto` uses the `doctor` recommendation. On macOS it recommends `metal`. Generation uses the first installed build in CUDA, Vulkan, Metal, CPU order unless you pass `--backend`. Setup passes `--backend vulkan` to the audio.cpp build script explicitly because the build script can select CUDA when the toolkit is installed. Builds take a few minutes.

## macOS

Setup builds audio.cpp with its Metal script (`scripts/build_metal.sh`) into `build/macos-metal-release`. Install the tools first:

```bash
xcode-select --install
brew install cmake ffmpeg opencc
```

Or install audio.cpp from Homebrew. Setup then reuses that `audiocpp_cli` and only downloads the model:

```bash
brew tap 0xShug0/audio-cpp
brew trust 0xShug0/audio-cpp
brew install audio-cpp
```

## Windows via WSL2

The skill uses audio.cpp's Linux build script. Run `wsl --install` in PowerShell and restart. In Ubuntu, install the tools:

```bash
sudo apt update && sudo apt install -y git cmake build-essential ffmpeg python3 opencc
```

Run Claude Code or Codex in Ubuntu and follow [Install](../README.md#install) there.

## Storage and overrides

- Runtime defaults to `~/.local/share/voxcpm2-tts` (`VOXCPM2_TTS_HOME`).
- audio.cpp defaults to `<runtime>/audio.cpp` (`AUDIOCPP_HOME`). Setup preserves the models already compiled for the chosen backend when adding `voxcpm2`. `AUDIOCPP_REPO` overrides the source repository. For a custom build, set `AUDIOCPP_CLI` and, if needed, `AUDIOCPP_BACKEND` (default `vulkan`, `metal` on macOS).
- Q8 GGUF takes about 2.8 GiB at `models/VoxCPM2-GGUF/voxcpm2-q8_0.gguf` inside the checkout. Set `VOXCPM2_MODEL` to select a model file explicitly. [GGUF files](https://huggingface.co/audio-cpp/audio.cpp-gguf/tree/main/VoxCPM2-GGUF)
- `--with-whisper` adds faster-whisper in `<runtime>/venv-whisper`. Override its interpreter with `WHISPER_PYTHON`. Weights go in the Hugging Face cache (`HF_HOME`, default `~/.cache/huggingface`), and `WHISPER_MODEL` selects the model (default `large-v3`, about 3 GB).

## Measured speed

With Q8 GGUF and Vulkan on an Intel Core Ultra 5 laptop iGPU, a line takes ~10 s with the default voice or ~12 s with a clone, including model load. Additional lines in the same batch are faster.

audio.cpp reports about 6 s per request for VoxCPM2 on Metal on an Apple M4 Pro.

The official Python release reports about 8 GB VRAM and a real-time factor of ~0.3 on an RTX 4090. [VoxCPM2 model card](https://huggingface.co/openbmb/VoxCPM2)
