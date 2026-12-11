# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

[audio.cpp](https://github.com/0xShug0/audio.cpp)를 통해 OpenBMB의 VoxCPM2로 로컬에서 텍스트를 음성으로 바꾸는 비공식 Claude Code 및 Codex skill입니다.

## 기능

- 기본 음성, 음성 디자인, 음성 복제를 지원하며 스타일이나 정확한 대본을 지정할 수 있습니다.
- 중국어·영어 혼합 문장과 중국어 방언을 포함해 30개 언어를 오프라인으로 생성합니다.
- JSON 일괄 처리, seed를 저장하는 여러 테이크, 선택적 Whisper 검증을 지원합니다.
- 기본으로 WAV와 MP3를 출력하며, OGG, 원본 오디오, HTML 미리보기도 선택할 수 있습니다.

## 설치

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

또는 에이전트에게 설치를 요청하세요.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

한 프로젝트에서만 쓰려면 프로젝트 안의 `.claude/skills/voxcpm2-tts` 또는 `.agents/skills/voxcpm2-tts`에 clone하세요. 필요하면 에이전트를 다시 시작하세요.

Linux x86-64 또는 macOS와 Python 3.9+, 그리고 `git`, `cmake`, `ffmpeg`가 필요합니다. 중국어에는 OpenCC를 설치하세요. [백엔드 요구 사항](../references/hardware.md), [WSL2를 통한 Windows](../references/hardware.md#windows-via-wsl2), [OpenCC 설치 명령](../references/troubleshooting.md)을 참고하세요.

## 사용법

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex (`/skills`에서도 선택 가능)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### 그냥 말로 요청하기

```
차분한 남성 목소리로 이 대사를 읽어 줘: "성문은 새벽에 열린다."
me.wav로 내 목소리를 복제해서 "플레이해 주셔서 감사합니다!"라고 말해 줘
상점 주인의 인사말을 3가지 버전으로, Godot용 ogg로 만들어 줘
dialogue.json의 모든 대사를 VoxCPM2로 녹음하고 단어를 하나하나 확인해 줘
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | 시스템, GPU, 도구, 설치된 빌드를 변경 없이 점검 |
| `setup` | 빌드와 다운로드 계획을 세우고 승인 후 설치 |
| `say` | 기본 음성으로 읽기 |
| `design` | 설명한 음성이나 방언으로 읽기 |
| `clone` | 사용 권한이 있는 녹음의 목소리로 읽기 |
| `codex-rule` | [GPU 접근용 Codex 규칙](../references/troubleshooting.md#gpu_not_visible) 출력 |

출력은 프로젝트의 `./voxcpm2-tts-output/<time>-<name>/`에 저장됩니다. [CLI 예시](../references/pitfalls.md#cli-examples)를 참고하세요.

## 하드웨어

Vulkan은 내장 GPU를 포함한 Intel 및 AMD GPU에서 동작합니다. CUDA는 NVIDIA가 필요합니다. CPU 빌드도 있습니다. macOS(Apple Silicon 또는 Intel)에서는 audio.cpp가 Metal로 동작합니다. [벤치마크와 저장 공간](../references/hardware.md)

## 할 수 없는 것

VoxCPM2는 단어를 잘못 읽거나, 디자인한 음성이 테이크마다 달라지거나, 참조 화자의 억양을 다른 언어로 옮길 수 있습니다. [주의할 점과 해결 방법](../references/pitfalls.md)

## 관련 글

- 모델 실측: [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning)
- TTS 내장 음성 비교: [무료 TTS 12종 비교: 오픈소스 모델의 내장 음성](https://terryl.in/ko/blog/open-source-tts-builtin-voices)
- 음성 클론 비교: [오픈소스 TTS 11종으로 보이스 클로닝 테스트: AI 목소리 복제 비교](https://terryl.in/ko/blog/open-source-tts-voice-cloning)

## 관련 저장소

| 저장소 | 모델 | 실측 글 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS로 AI 목소리 복제: 영어 5문장 중 4문장을 정확히 읽었다](https://terryl.in/ko/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning) |

## 라이선스

이 skill은 [MIT](../LICENSE)입니다. VoxCPM2는 [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE)이며 상업적 이용이 가능합니다. [라이선스 상세](../references/license.md)를 참고하세요.

## 작성자의 다른 글

[게임 개발을 위한 AI 도구 글, 15개 언어](https://terryl.in/ko/blog)
