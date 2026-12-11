# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 和 Codex skill，通过 [audio.cpp](https://github.com/0xShug0/audio.cpp) 在本地用 OpenBMB 的 VoxCPM2 做文本转语音。

## 功能

- 默认音色、音色设计和声音克隆，可额外指定风格或提供准确的文本稿。
- 离线生成 30 种语言的语音，包括中英混读和中文方言。
- JSON 批量处理、多个版本并保存 seed，可选用 Whisper 校验。
- 默认输出 WAV 和 MP3，可选 OGG、原始音频和 HTML 试听页。

## 安装

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

或者让你的 agent 来安装。

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

只给单个项目用的话，clone 到项目里的 `.claude/skills/voxcpm2-tts` 或 `.agents/skills/voxcpm2-tts`。必要时重启 agent。

需要 Linux x86-64 或 macOS，搭配 Python 3.9+，以及 `git`、`cmake` 和 `ffmpeg`。中文需要安装 OpenCC。参见[后端要求](../references/hardware.md)、[通过 WSL2 在 Windows 上使用](../references/hardware.md#windows-via-wsl2)和 [OpenCC 安装命令](../references/troubleshooting.md)。

## 使用方法

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex （也可以从 `/skills` 中选择）

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### 或者直接说

```
用沉稳的男声读这句：“城门在黎明时打开。”
用 me.wav 克隆我的声音，说“感谢游玩！”
商店老板的招呼语给我 3 个版本，输出 Godot 用的 ogg
用 VoxCPM2 给 dialogue.json 里的每句台词配音，并检查每个字
```

| 子命令 | 作用 |
|---|---|
| `doctor` | 检查系统、GPU、工具和已安装的构建，不做任何改动 |
| `setup` | 规划构建和下载内容，经你同意后安装 |
| `say` | 用默认音色朗读 |
| `design` | 用你描述的音色或方言朗读 |
| `clone` | 用你有权使用的录音中的声音朗读 |
| `codex-rule` | 输出[让 Codex 访问 GPU 的规则](../references/troubleshooting.md#gpu_not_visible) |

输出保存在你项目里的 `./voxcpm2-tts-output/<time>-<name>/`。参见 [CLI 示例](../references/pitfalls.md#cli-examples)。

## 硬件

Vulkan 支持 Intel 和 AMD 显卡，包括集成显卡。CUDA 需要 NVIDIA。也可以用 CPU 构建。在 macOS（Apple Silicon 或 Intel）上，audio.cpp 使用 Metal 运行。[性能测试与存储空间](../references/hardware.md)

## 做不到的事

VoxCPM2 可能读错字，设计出来的音色在不同版本之间会有差异，也可能把参考说话人的口音带到其他语言。[常见问题与解决方法](../references/pitfalls.md)

## 相关文章

- 模型实测：[VoxCPM2 实测：3 GB 的免费 AI 声音克隆，中英夹杂也念得好](https://terryl.in/zh-cn/blog/voxcpm2-voice-cloning)
- TTS 内置声音比较：[免费文字转语音：12 款开源 TTS 内置音色对比](https://terryl.in/zh-cn/blog/open-source-tts-builtin-voices)
- 声音克隆比较：[AI 声音克隆实测：11 款开源 TTS 的声音相似度和错字率](https://terryl.in/zh-cn/blog/open-source-tts-voice-cloning)

## 相关 repo

| Repo | 模型 | 实测文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [VoxCPM2 实测：3 GB 的免费 AI 声音克隆，中英夹杂也念得好](https://terryl.in/zh-cn/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免费 AI 配音，可商用：Kokoro TTS 为游戏角色配音](https://terryl.in/zh-cn/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 实测：免费可商用的 AI声音克隆](https://terryl.in/zh-cn/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 实测：中英夹杂声音克隆，没有独显也能跑](https://terryl.in/zh-cn/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教程：免费开源 AI 声音克隆，CPU 也能跑](https://terryl.in/zh-cn/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教程：免费 AI 声音克隆，Intel 核显一句约 8 秒](https://terryl.in/zh-cn/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 实测：免费 AI 声音克隆，笔记本 CPU 也能跑](https://terryl.in/zh-cn/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 实测：智谱开源 AI声音克隆，免费可商用](https://terryl.in/zh-cn/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 实测：B 站开源 AI 声音克隆，免费可商用](https://terryl.in/zh-cn/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 实测：支持 646 种语言的声音克隆，非商用 TTS](https://terryl.in/zh-cn/blog/omnivoice-voice-cloning) |

## 许可证

本 skill 采用 [MIT](../LICENSE) 许可证。VoxCPM2 采用 [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE)，允许商用。参见[许可证说明](../references/license.md)。

## 作者的其他文章

[用 15 种语言撰写的游戏开发 AI 工具文章](https://terryl.in/zh-cn/blog)
