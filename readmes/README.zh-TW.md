# voxcpm2-tts

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 與 Codex skill，透過 [audio.cpp](https://github.com/0xShug0/audio.cpp) 在本機用 OpenBMB 的 VoxCPM2 做文字轉語音。

## 功能

- 預設聲音、聲音設計和聲音複製，可另外指定風格或提供精確的逐字稿。
- 離線產生 30 種語言的語音，包含中英夾雜和中文方言。
- JSON 批次處理、多個版本並保存 seed，可選用 Whisper 檢查。
- 預設輸出 WAV 和 MP3，可選 OGG、原始音訊和 HTML 試聽頁。

## 安裝

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

或請你的 agent 安裝。

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

只給單一專案用的話，clone 到專案裡的 `.claude/skills/voxcpm2-tts` 或 `.agents/skills/voxcpm2-tts`。必要時重新啟動 agent。

需要 Linux x86-64 或 macOS，搭配 Python 3.9+，以及 `git`、`cmake` 和 `ffmpeg`。中文需要安裝 OpenCC。詳見[後端需求](../references/hardware.md)、[透過 WSL2 在 Windows 上使用](../references/hardware.md#windows-via-wsl2)和 [OpenCC 安裝指令](../references/troubleshooting.md)。

## 使用方式

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex （也可以從 `/skills` 選擇）

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### 或直接用說的

```
用沉穩的男聲唸這句：「城門在黎明時打開。」
用 me.wav 複製我的聲音，說「感謝遊玩！」
商店老闆的招呼語給我 3 個版本，輸出 Godot 用的 ogg
用 VoxCPM2 替 dialogue.json 裡的每句台詞配音，並檢查每個字
```

| 子指令 | 用途 |
|---|---|
| `doctor` | 檢查系統、GPU、工具和已安裝的建置，不做任何變更 |
| `setup` | 規劃建置與下載內容，經你同意後安裝 |
| `say` | 用預設聲音朗讀 |
| `design` | 用你描述的聲音或方言朗讀 |
| `clone` | 用你有權使用的錄音裡的聲音朗讀 |
| `codex-rule` | 印出[讓 Codex 存取 GPU 的規則](../references/troubleshooting.md#gpu_not_visible) |

輸出放在你專案裡的 `./voxcpm2-tts-output/<time>-<name>/`。詳見 [CLI 範例](../references/pitfalls.md#cli-examples)。

## 硬體

Vulkan 支援 Intel 和 AMD 顯示晶片，包含內顯。CUDA 需要 NVIDIA。也可以用 CPU 建置。在 macOS（Apple Silicon 或 Intel）上，audio.cpp 使用 Metal 執行。[效能測試與儲存空間](../references/hardware.md)

## 做不到的事

VoxCPM2 可能唸錯字，設計出來的聲音在不同版本之間會有差異，也可能把參考說話者的口音帶到其他語言。[常見問題與解法](../references/pitfalls.md)

## 相關文章

- 模型實測：[VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning)
- TTS 內建聲音比較：[免費文字轉語音推薦：12 款開源 TTS 內建聲音比較](https://terryl.in/zh-tw/blog/open-source-tts-builtin-voices)
- 聲音克隆比較：[AI 聲音克隆比較：11 款免費開源 TTS 模型實測](https://terryl.in/zh-tw/blog/open-source-tts-voice-cloning)

## 相關 repo

| Repo | 模型 | 實測文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 實測：智譜開源的中英文 AI 聲音克隆，可商用](https://terryl.in/zh-tw/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning) |

## 授權

這個 skill 採用 [MIT](../LICENSE) 授權。VoxCPM2 採用 [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE)，可以商用。詳見[授權說明](../references/license.md)。

## 作者的其他文章

[用 15 種語言寫的遊戲開發 AI 工具文章](https://terryl.in/zh-tw/blog)
