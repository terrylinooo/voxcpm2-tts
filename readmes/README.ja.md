# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

OpenBMB の VoxCPM2 を [audio.cpp](https://github.com/0xShug0/audio.cpp) 経由で使い、ローカルでテキスト読み上げを行う非公式の Claude Code / Codex 用 skill です。

## できること

- デフォルト音声、ボイスデザイン、ボイスクローンに対応し、スタイルや正確な書き起こしも指定できます。
- 中国語と英語の混在や中国語の方言を含む 30 言語をオフラインで読み上げます。
- JSON でのバッチ処理、seed を保存した複数テイク、Whisper による確認（任意）に対応します。
- デフォルトで WAV と MP3 を出力し、OGG、生の音声、HTML プレビューも出力できます。

## インストール

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

エージェントにインストールを頼むこともできます。

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

特定のプロジェクトだけで使う場合は、プロジェクト内の `.claude/skills/voxcpm2-tts` または `.agents/skills/voxcpm2-tts` に clone します。必要ならエージェントを再起動してください。

Linux x86-64 または macOS、Python 3.9+ と `git`、`cmake`、`ffmpeg` が必要です。中国語には OpenCC をインストールしてください。[バックエンドの要件](../references/hardware.md)、[WSL2 経由の Windows](../references/hardware.md#windows-via-wsl2)、[OpenCC のインストールコマンド](../references/troubleshooting.md)を参照してください。

## 使い方

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex （`/skills` からも選べます）

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### 自然な言葉で頼む

```
落ち着いた男性の声でこのセリフを読んで：「門は夜明けに開く。」
me.wav から私の声をクローンして「遊んでくれてありがとう！」と言って
店主のあいさつを 3 パターン作って、Godot 用に ogg で
dialogue.json の全セリフを VoxCPM2 で読み上げて、一語ずつ確認して
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | システム、GPU、ツール、インストール済みのビルドを変更せずに確認 |
| `setup` | ビルドとダウンロードの計画を立て、承認後にインストール |
| `say` | デフォルト音声で読み上げ |
| `design` | 説明した声や方言で読み上げ |
| `clone` | 使用する権利がある録音の声で読み上げ |
| `codex-rule` | [GPU にアクセスするための Codex ルール](../references/troubleshooting.md#gpu_not_visible)を出力 |

出力はプロジェクト内の `./voxcpm2-tts-output/<time>-<name>/` に保存されます。[CLI の例](../references/pitfalls.md#cli-examples)を参照してください。

## ハードウェア

Vulkan は内蔵 GPU を含む Intel と AMD の GPU で動作します。CUDA には NVIDIA が必要です。CPU ビルドもあります。macOS（Apple Silicon または Intel）では audio.cpp が Metal で動作します。[ベンチマークとストレージ](../references/hardware.md)

## できないこと

VoxCPM2 は単語を読み間違えたり、デザインした声がテイクごとに変わったり、参照話者のなまりを別の言語に持ち込んだりすることがあります。[よくある問題と対処法](../references/pitfalls.md)

## 関連記事

- モデル実測：[VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning)
- TTS 内蔵音声の比較：[無料でAI読み上げ：オープンソースTTS 12種の内蔵音声比較](https://terryl.in/ja/blog/open-source-tts-builtin-voices)
- 音声クローンの比較：[ボイスクローン比較：無料で使えるオープンソースTTS 11種を検証](https://terryl.in/ja/blog/open-source-tts-voice-cloning)

## 関連リポジトリ

| リポジトリ | モデル | 実測記事 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTSのボイスクローンを試す：中国語と英語のみ](https://terryl.in/ja/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning) |

## ライセンス

この skill は [MIT](../LICENSE) です。VoxCPM2 は [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE) で、商用利用できます。[ライセンスの詳細](../references/license.md)を参照してください。

## 作者のその他の記事

[ゲーム開発のための AI ツール](https://terryl.in/ja/blog)（15 言語）
