# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Ein inoffizieller Skill für Claude Code und Codex für lokale Sprachausgabe mit VoxCPM2 von OpenBMB über [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Funktionen

- Standardstimme, Stimmdesign und Klonen, optional mit Stil oder exaktem Transkript.
- Offline-Sprachausgabe in 30 Sprachen, auch gemischt Chinesisch und Englisch sowie chinesische Dialekte.
- JSON-Batches, mehrere Takes mit gespeicherten Seeds und optionale Prüfung mit Whisper.
- Standardmäßig WAV und MP3, optional OGG, Rohaudio und eine HTML-Vorschau.

## Installation

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

Oder bitte deinen Agenten darum.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

Für ein einzelnes Projekt klonst du nach `.claude/skills/voxcpm2-tts` oder `.agents/skills/voxcpm2-tts` im Projekt. Starte den Agenten bei Bedarf neu.

Benötigt werden Linux x86-64 oder macOS und Python 3.9+ mit `git`, `cmake` und `ffmpeg`. Für Chinesisch installierst du OpenCC. Siehe [Backend-Anforderungen](../references/hardware.md), [Windows über WSL2](../references/hardware.md#windows-via-wsl2) und [OpenCC-Installationsbefehle](../references/troubleshooting.md).

## Verwendung

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex (auch über `/skills` verfügbar)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### Oder einfach sagen

```
Lies diesen Satz mit einer ruhigen Männerstimme: „Das Tor öffnet sich im Morgengrauen.“
Klone meine Stimme aus me.wav und sag „Danke fürs Spielen!“
Gib mir 3 Versionen der Begrüßung des Händlers, als ogg für Godot
Vertone alle Zeilen in dialogue.json mit VoxCPM2 und prüfe jedes Wort
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Prüft System, GPU, Tools und installierte Builds, ohne etwas zu ändern |
| `setup` | Plant Build und Download und installiert nach Freigabe |
| `say` | Liest mit der Standardstimme |
| `design` | Liest mit einer Stimme oder einem Dialekt, den du beschreibst |
| `clone` | Liest mit der Stimme einer Aufnahme, die du nutzen darfst |
| `codex-rule` | Gibt eine [Codex-Regel für den GPU-Zugriff](../references/troubleshooting.md#gpu_not_visible) aus |

Die Ausgabe landet in `./voxcpm2-tts-output/<time>-<name>/` in deinem Projekt. Siehe [CLI-Beispiele](../references/pitfalls.md#cli-examples).

## Hardware

Vulkan läuft auf Intel- und AMD-GPUs, auch auf integrierten. CUDA erfordert NVIDIA. Ein CPU-Build ist ebenfalls verfügbar. Unter macOS (Apple Silicon oder Intel) läuft audio.cpp mit Metal. [Benchmarks und Speicherbedarf](../references/hardware.md)

## Was es nicht kann

VoxCPM2 kann Wörter falsch aussprechen, eine designte Stimme zwischen Takes verändern und den Akzent der Referenzstimme in eine andere Sprache übertragen. [Stolperfallen und Lösungen](../references/pitfalls.md)

## Verwandte Artikel

- Praxistest: [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning)
- Vergleich der integrierten TTS-Stimmen: [Gratis-TTS im Test: integrierte Stimmen bei 12 Modellen](https://terryl.in/de/blog/open-source-tts-builtin-voices)
- Vergleich des Voice Cloning: [Stimme klonen mit KI: 11 Open-Source-Modelle im Test](https://terryl.in/de/blog/open-source-tts-voice-cloning)

## Verwandte Repos

| Repo | Modell | Testartikel |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS kann per KI eine Stimme klonen](https://terryl.in/de/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning) |

## Lizenz

Der Skill steht unter [MIT](../LICENSE). VoxCPM2 steht unter [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE) und erlaubt kommerzielle Nutzung. Siehe [Lizenzdetails](../references/license.md).

## Mehr vom Autor

[KI-Tools für die Spieleentwicklung in 15 Sprachen](https://terryl.in/de/blog)
