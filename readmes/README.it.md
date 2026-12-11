# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Uno skill non ufficiale per Claude Code e Codex per la sintesi vocale in locale con VoxCPM2 di OpenBMB tramite [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Cosa fa

- Voce predefinita, design della voce e clonazione, con stile opzionale o trascrizione esatta.
- Sintesi offline in 30 lingue, compreso cinese misto a inglese e dialetti cinesi.
- Batch in JSON, più take con seed salvati e verifica opzionale con Whisper.
- WAV e MP3 di default; OGG, audio grezzo e anteprima HTML opzionali.

## Installazione

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

Oppure chiedi al tuo agente.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

Per un solo progetto, clona in `.claude/skills/voxcpm2-tts` o `.agents/skills/voxcpm2-tts` dentro il progetto. Riavvia l'agente se serve.

Servono Linux x86-64 o macOS e Python 3.9+ con `git`, `cmake` e `ffmpeg`. Per il cinese installa OpenCC. Vedi [requisiti del backend](../references/hardware.md), [Windows tramite WSL2](../references/hardware.md#windows-via-wsl2) e [comandi di installazione di OpenCC](../references/troubleshooting.md).

## Uso

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex (disponibile anche da `/skills`)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### Oppure chiedilo a parole

```
Leggi questa battuta con una voce maschile calma: «Il cancello si apre all'alba.»
Clona la mia voce da me.wav e di' «Grazie per aver giocato!»
Dammi 3 versioni del saluto del bottegaio, in ogg per Godot
Doppia tutte le battute di dialogue.json con VoxCPM2 e controlla ogni parola
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Controlla sistema, GPU, strumenti e build installate senza modificare nulla |
| `setup` | Pianifica build e download, poi installa dopo l'approvazione |
| `say` | Legge con la voce predefinita |
| `design` | Legge con una voce o un dialetto che descrivi |
| `clone` | Legge con la voce di una registrazione che hai il diritto di usare |
| `codex-rule` | Stampa una [regola Codex per l'accesso alla GPU](../references/troubleshooting.md#gpu_not_visible) |

L'output va in `./voxcpm2-tts-output/<time>-<name>/` nel tuo progetto. Vedi gli [esempi CLI](../references/pitfalls.md#cli-examples).

## Hardware

Vulkan funziona su GPU Intel e AMD, comprese quelle integrate. CUDA richiede NVIDIA. È disponibile anche una build per CPU. Su macOS (Apple Silicon o Intel) audio.cpp usa Metal. [Benchmark e spazio su disco](../references/hardware.md)

## Cosa non può fare

VoxCPM2 può pronunciare male le parole, far variare una voce progettata tra un take e l'altro e portare l'accento del parlante di riferimento in un'altra lingua. [Insidie e soluzioni](../references/pitfalls.md)

## Articoli correlati

- Test del modello: [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning)
- Confronto delle voci integrate TTS: [Text to speech gratis: voci integrate di 12 modelli a confronto](https://terryl.in/it/blog/open-source-tts-builtin-voices)
- Confronto della clonazione vocale: [Voice cloning open source: 11 modelli TTS gratuiti a confronto](https://terryl.in/it/blog/open-source-tts-voice-cloning)

## Repo correlati

| Repo | Modello | Articolo di test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning) |

## Licenza

Lo skill è [MIT](../LICENSE). VoxCPM2 è [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE) e consente l'uso commerciale. Vedi i [dettagli sulla licenza](../references/license.md).

## Altro dall'autore

[Strumenti di IA per lo sviluppo di videogiochi in 15 lingue](https://terryl.in/it/blog)
