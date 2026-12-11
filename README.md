# voxcpm2-tts

**English** · [繁體中文](readmes/README.zh-TW.md) · [简体中文](readmes/README.zh-CN.md) · [日本語](readmes/README.ja.md) · [한국어](readmes/README.ko.md) · [Français](readmes/README.fr.md) · [Deutsch](readmes/README.de.md) · [Español](readmes/README.es.md) · [Português](readmes/README.pt-BR.md) · [Italiano](readmes/README.it.md) · [Русский](readmes/README.ru.md) · [Türkçe](readmes/README.tr.md) · [العربية](readmes/README.ar.md) · [Tiếng Việt](readmes/README.vi.md) · [Bahasa Indonesia](readmes/README.id.md)

An unofficial Claude Code and Codex skill for local text to speech with OpenBMB's VoxCPM2 via [audio.cpp](https://github.com/0xShug0/audio.cpp).

## What it does

- Default voice, voice design and cloning with optional style or an exact transcript.
- Offline speech in 30 languages, including mixed Chinese and English and Chinese dialects.
- JSON batches, multiple takes with saved seeds, and optional Whisper checks.
- WAV and MP3 by default, optional OGG, raw audio and an HTML preview.

## Install

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

Or ask your agent.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

For a project install, clone into `.claude/skills/voxcpm2-tts` or `.agents/skills/voxcpm2-tts` in the project. Restart the agent if needed.

Use Linux x86-64 or macOS and Python 3.9+ with `git`, `cmake` and `ffmpeg`. Install OpenCC for Chinese. See [backend requirements](references/hardware.md), [Windows via WSL2](references/hardware.md#windows-via-wsl2) and [OpenCC install commands](references/troubleshooting.md).

## Use

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex (also available from `/skills`)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### Or just say it

```
Read this line in a calm male voice: "The gate opens at dawn."
Clone my voice from me.wav and say "Thanks for playing!"
Give me 3 versions of the shopkeeper's greeting, as ogg for Godot
Voice all the lines in dialogue.json with VoxCPM2 and check every word
```

| Subcommand | What it does |
|---|---|
| `doctor` | Checks system, GPU, tools and installed builds without changes |
| `setup` | Plans the build and download, then installs after approval |
| `say` | Reads with the default voice |
| `design` | Reads with a voice or dialect you describe |
| `clone` | Reads in the voice of a recording you have the right to use |
| `codex-rule` | Prints a [Codex rule for GPU access](references/troubleshooting.md#gpu_not_visible) |

Output goes to `./voxcpm2-tts-output/<time>-<name>/` in your project. See [CLI examples](references/pitfalls.md#cli-examples).

## Hardware

Vulkan works on Intel and AMD GPUs, including integrated GPUs. CUDA requires NVIDIA. A CPU build is also available. On macOS (Apple Silicon or Intel), audio.cpp runs on Metal. [Benchmarks and storage](references/hardware.md)

## What it cannot do

VoxCPM2 can mispronounce words, vary a designed voice between takes, and carry a reference speaker's accent into another language. [Pitfalls and fixes](references/pitfalls.md)

## Hands-on tests

- Hands-on test: [Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning)
- TTS built-in voice comparison: [Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
- Voice cloning comparison: [AI Voice Cloning: I Tested 11 Free, Open Source TTS Models](https://terryl.in/en/blog/open-source-tts-voice-cloning)

## Related repos

| Repo | Model | Test article |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning) |

## License

The skill is [MIT](LICENSE). VoxCPM2 is [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE) and allows commercial use. See [license details](references/license.md).

## More from the author

[AI tools for game development in 15 languages](https://terryl.in/en/blog)
