# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill non officiel pour Claude Code et Codex qui fait de la synthèse vocale en local avec VoxCPM2 d'OpenBMB, via [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Fonctionnalités

- Voix par défaut, conception de voix et clonage, avec un style optionnel ou une transcription exacte.
- Synthèse hors ligne dans 30 langues, y compris le chinois mêlé d'anglais et des dialectes chinois.
- Lots en JSON, plusieurs prises avec seeds enregistrées et vérification optionnelle avec Whisper.
- WAV et MP3 par défaut, OGG, audio brut et aperçu HTML en option.

## Installation

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

Ou demandez à votre agent.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

Pour un seul projet, clonez dans `.claude/skills/voxcpm2-tts` ou `.agents/skills/voxcpm2-tts` à l'intérieur du projet. Redémarrez l'agent si nécessaire.

Il faut Linux x86-64 ou macOS et Python 3.9+ avec `git`, `cmake` et `ffmpeg`. Installez OpenCC pour le chinois. Voir les [prérequis du backend](../references/hardware.md), [Windows via WSL2](../references/hardware.md#windows-via-wsl2) et les [commandes d'installation d'OpenCC](../references/troubleshooting.md).

## Utilisation

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex (aussi disponible via `/skills`)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### Ou demandez simplement

```
Lis cette réplique avec une voix d'homme calme : « La porte s'ouvre à l'aube. »
Clone ma voix à partir de me.wav et dis « Merci d'avoir joué ! »
Donne-moi 3 versions du salut du marchand, en ogg pour Godot
Fais lire toutes les répliques de dialogue.json avec VoxCPM2 et vérifie chaque mot
```

| Sous-commande | Rôle |
|---|---|
| `doctor` | Vérifie le système, le GPU, les outils et les builds installés sans rien modifier |
| `setup` | Prépare le plan de build et de téléchargement, puis installe après accord |
| `say` | Lit avec la voix par défaut |
| `design` | Lit avec une voix ou un dialecte que vous décrivez |
| `clone` | Lit avec la voix d'un enregistrement que vous avez le droit d'utiliser |
| `codex-rule` | Affiche une [règle Codex pour l'accès au GPU](../references/troubleshooting.md#gpu_not_visible) |

Les fichiers sont écrits dans `./voxcpm2-tts-output/<time>-<name>/` de votre projet. Voir les [exemples CLI](../references/pitfalls.md#cli-examples).

## Matériel

Vulkan fonctionne sur les GPU Intel et AMD, y compris les GPU intégrés. CUDA nécessite NVIDIA. Un build CPU est aussi disponible. Sous macOS (Apple Silicon ou Intel), audio.cpp utilise Metal. [Benchmarks et stockage](../references/hardware.md)

## Limites

VoxCPM2 peut mal prononcer des mots, faire varier une voix conçue d'une prise à l'autre et transférer l'accent du locuteur de référence dans une autre langue. [Pièges et solutions](../references/pitfalls.md)

## Articles liés

- Test du modèle: [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning)
- Comparatif des voix intégrées TTS: [Synthèse vocale gratuite : les voix intégrées de 12 modèles](https://terryl.in/fr/blog/open-source-tts-builtin-voices)
- Comparatif du clonage vocal: [Clonage de voix en local avec 11 modèles open source gratuits](https://terryl.in/fr/blog/open-source-tts-voice-cloning)

## Dépôts liés

| Dépôt | Modèle | Article de test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS à l’essai : le clonage de voix](https://terryl.in/fr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning) |

## Licence

Le skill est sous licence [MIT](../LICENSE). VoxCPM2 est sous [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE) et autorise l'usage commercial. Voir les [détails de licence](../references/license.md).

## Du même auteur

[Outils d'IA pour le développement de jeux, en 15 langues](https://terryl.in/fr/blog)
