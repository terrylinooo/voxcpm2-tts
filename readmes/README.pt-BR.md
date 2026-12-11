# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Um skill não oficial para Claude Code e Codex que converte texto em fala localmente com o VoxCPM2 da OpenBMB via [audio.cpp](https://github.com/0xShug0/audio.cpp).

## O que faz

- Voz padrão, design de voz e clonagem, com estilo opcional ou transcrição exata.
- Fala offline em 30 idiomas, incluindo chinês misturado com inglês e dialetos chineses.
- Lotes em JSON, várias tomadas com seeds salvas e verificação opcional com Whisper.
- WAV e MP3 por padrão; OGG, áudio bruto e prévia em HTML opcionais.

## Instalação

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

Ou peça ao seu agente.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

Para um único projeto, clone em `.claude/skills/voxcpm2-tts` ou `.agents/skills/voxcpm2-tts` dentro do projeto. Reinicie o agente se necessário.

Use Linux x86-64 ou macOS e Python 3.9+ com `git`, `cmake` e `ffmpeg`. Instale o OpenCC para chinês. Veja os [requisitos do backend](../references/hardware.md), [Windows via WSL2](../references/hardware.md#windows-via-wsl2) e os [comandos de instalação do OpenCC](../references/troubleshooting.md).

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

Codex (também disponível em `/skills`)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### Ou simplesmente peça

```
Leia esta fala com uma voz masculina calma: "O portão abre ao amanhecer."
Clone minha voz a partir de me.wav e diga "Obrigado por jogar!"
Me dê 3 versões da saudação do lojista, em ogg para o Godot
Dê voz a todas as falas de dialogue.json com o VoxCPM2 e confira cada palavra
```

| Subcomando | O que faz |
|---|---|
| `doctor` | Verifica sistema, GPU, ferramentas e builds instalados sem alterar nada |
| `setup` | Planeja o build e o download e instala após aprovação |
| `say` | Lê com a voz padrão |
| `design` | Lê com uma voz ou dialeto que você descreve |
| `clone` | Lê com a voz de uma gravação que você tem direito de usar |
| `codex-rule` | Mostra uma [regra do Codex para acesso à GPU](../references/troubleshooting.md#gpu_not_visible) |

A saída vai para `./voxcpm2-tts-output/<time>-<name>/` no seu projeto. Veja os [exemplos de CLI](../references/pitfalls.md#cli-examples).

## Hardware

O Vulkan funciona em GPUs Intel e AMD, inclusive integradas. CUDA exige NVIDIA. Também há um build para CPU. No macOS (Apple Silicon ou Intel), o audio.cpp usa Metal. [Benchmarks e armazenamento](../references/hardware.md)

## O que não faz

O VoxCPM2 pode pronunciar palavras errado, variar uma voz projetada entre tomadas e levar o sotaque do locutor de referência para outro idioma. [Armadilhas e soluções](../references/pitfalls.md)

## Artigos relacionados

- Teste do modelo: [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning)
- Comparativo de vozes integradas TTS: [Texto em voz grátis: 12 modelos, com foco nas vozes integradas](https://terryl.in/pt/blog/open-source-tts-builtin-voices)
- Comparativo de clonagem de voz: [Testei 11 modelos open source para clonar voz com IA](https://terryl.in/pt/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artigo de teste |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS para clonar voz com IA em chinês e inglês](https://terryl.in/pt/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning) |

## Licença

O skill é [MIT](../LICENSE). O VoxCPM2 é [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE) e permite uso comercial. Veja os [detalhes de licença](../references/license.md).

## Mais do autor

[Ferramentas de IA para desenvolvimento de jogos em 15 idiomas](https://terryl.in/pt/blog)
