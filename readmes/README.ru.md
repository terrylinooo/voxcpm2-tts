# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Неофициальный skill для Claude Code и Codex: локальный синтез речи с VoxCPM2 от OpenBMB через [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Возможности

- Голос по умолчанию, дизайн голоса и клонирование, с необязательным стилем или точной расшифровкой.
- Офлайн-синтез на 30 языках, включая смесь китайского с английским и китайские диалекты.
- Пакеты в JSON, несколько дублей с сохранёнными seed и необязательная проверка через Whisper.
- По умолчанию WAV и MP3, по желанию OGG, сырое аудио и HTML-превью.

## Установка

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

Или попросите агента.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

Для одного проекта клонируйте в `.claude/skills/voxcpm2-tts` или `.agents/skills/voxcpm2-tts` внутри проекта. При необходимости перезапустите агента.

Нужны Linux x86-64 или macOS и Python 3.9+ с `git`, `cmake` и `ffmpeg`. Для китайского установите OpenCC. См. [требования к бэкенду](../references/hardware.md), [Windows через WSL2](../references/hardware.md#windows-via-wsl2) и [команды установки OpenCC](../references/troubleshooting.md).

## Использование

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex (также доступен через `/skills`)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### Или просто попросите

```
Прочитай эту реплику спокойным мужским голосом: «Ворота открываются на рассвете.»
Клонируй мой голос из me.wav и скажи «Спасибо за игру!»
Сделай 3 варианта приветствия торговца, в ogg для Godot
Озвучь все реплики из dialogue.json с VoxCPM2 и проверь каждое слово
```

| Подкоманда | Что делает |
|---|---|
| `doctor` | Проверяет систему, GPU, инструменты и установленные сборки без изменений |
| `setup` | Составляет план сборки и загрузки, устанавливает после одобрения |
| `say` | Читает голосом по умолчанию |
| `design` | Читает голосом или на диалекте по вашему описанию |
| `clone` | Читает голосом из записи, которую вы вправе использовать |
| `codex-rule` | Выводит [правило Codex для доступа к GPU](../references/troubleshooting.md#gpu_not_visible) |

Результаты сохраняются в `./voxcpm2-tts-output/<time>-<name>/` в вашем проекте. См. [примеры CLI](../references/pitfalls.md#cli-examples).

## Оборудование

Vulkan работает на GPU Intel и AMD, включая встроенные. Для CUDA нужна NVIDIA. Есть и сборка для CPU. На macOS (Apple Silicon или Intel) audio.cpp работает через Metal. [Бенчмарки и место на диске](../references/hardware.md)

## Ограничения

VoxCPM2 может неправильно произносить слова, менять созданный голос от дубля к дублю и переносить акцент референсного диктора в другой язык. [Подводные камни и решения](../references/pitfalls.md)

## Статьи по теме

- Тест модели: [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning)
- Сравнение встроенных голосов TTS: [Озвучка текста нейросетью: тест встроенных голосов 12 моделей](https://terryl.in/ru/blog/open-source-tts-builtin-voices)
- Сравнение клонирования голоса: [Клонирование голоса: сравнил 11 моделей TTS с открытым кодом](https://terryl.in/ru/blog/open-source-tts-voice-cloning)

## Связанные репозитории

| Репозиторий | Модель | Статья с тестом |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: клонирование голоса на китайском и английском](https://terryl.in/ru/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning) |

## Лицензия

Skill распространяется по лицензии [MIT](../LICENSE). VoxCPM2 — [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE), коммерческое использование разрешено. См. [подробности о лицензиях](../references/license.md).

## Другие статьи автора

[ИИ-инструменты для разработки игр на 15 языках](https://terryl.in/ru/blog)
