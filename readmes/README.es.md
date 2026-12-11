# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill no oficial para Claude Code y Codex que convierte texto a voz en local con VoxCPM2 de OpenBMB mediante [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Qué hace

- Voz predeterminada, diseño de voz y clonación, con estilo opcional o una transcripción exacta.
- Voz sin conexión en 30 idiomas, incluido chino mezclado con inglés y dialectos chinos.
- Lotes en JSON, varias tomas con seeds guardadas y verificación opcional con Whisper.
- WAV y MP3 por defecto; OGG, audio sin procesar y vista previa HTML opcionales.

## Instalación

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

O pídeselo a tu agente.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

Para un solo proyecto, clona en `.claude/skills/voxcpm2-tts` o `.agents/skills/voxcpm2-tts` dentro del proyecto. Reinicia el agente si hace falta.

Usa Linux x86-64 o macOS y Python 3.9+ con `git`, `cmake` y `ffmpeg`. Instala OpenCC para chino. Consulta los [requisitos del backend](../references/hardware.md), [Windows con WSL2](../references/hardware.md#windows-via-wsl2) y los [comandos de instalación de OpenCC](../references/troubleshooting.md).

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

Codex (también disponible desde `/skills`)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### O simplemente pídelo

```
Lee esta frase con una voz masculina tranquila: «La puerta se abre al amanecer.»
Clona mi voz de me.wav y di «¡Gracias por jugar!»
Dame 3 versiones del saludo del tendero, en ogg para Godot
Pon voz a todas las líneas de dialogue.json con VoxCPM2 y comprueba cada palabra
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Revisa el sistema, la GPU, las herramientas y las compilaciones instaladas sin cambiar nada |
| `setup` | Planifica la compilación y la descarga, e instala tras tu aprobación |
| `say` | Lee con la voz predeterminada |
| `design` | Lee con una voz o un dialecto que describas |
| `clone` | Lee con la voz de una grabación que tengas derecho a usar |
| `codex-rule` | Muestra una [regla de Codex para acceder a la GPU](../references/troubleshooting.md#gpu_not_visible) |

La salida va a `./voxcpm2-tts-output/<time>-<name>/` en tu proyecto. Consulta los [ejemplos de CLI](../references/pitfalls.md#cli-examples).

## Hardware

Vulkan funciona en GPU Intel y AMD, incluidas las integradas. CUDA requiere NVIDIA. También hay una compilación para CPU. En macOS (Apple Silicon o Intel), audio.cpp usa Metal. [Benchmarks y almacenamiento](../references/hardware.md)

## Qué no puede hacer

VoxCPM2 puede pronunciar mal palabras, variar una voz diseñada entre tomas y llevar el acento del hablante de referencia a otro idioma. [Problemas comunes y soluciones](../references/pitfalls.md)

## Artículos relacionados

- Prueba del modelo: [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning)
- Comparativa de voces integradas TTS: [Voces integradas a prueba: 12 modelos de texto a voz gratis](https://terryl.in/es/blog/open-source-tts-builtin-voices)
- Comparativa de clonación de voz: [Clonar voz con IA: puse a prueba 11 modelos de código abierto](https://terryl.in/es/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artículo de prueba |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS permite clonar voz con IA en dos idiomas](https://terryl.in/es/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning) |

## Licencia

El skill usa licencia [MIT](../LICENSE). VoxCPM2 usa [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE) y permite uso comercial. Consulta los [detalles de licencia](../references/license.md).

## Más del autor

[Herramientas de IA para desarrollo de videojuegos en 15 idiomas](https://terryl.in/es/blog)
