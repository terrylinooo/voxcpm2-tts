# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

skill غير رسمي لـ Claude Code وCodex لتحويل النص إلى كلام محليًا باستخدام VoxCPM2 من OpenBMB عبر [audio.cpp](https://github.com/0xShug0/audio.cpp).

## ما الذي يفعله

- صوت افتراضي وتصميم أصوات واستنساخ، مع أسلوب اختياري أو نص مطابق للتسجيل.
- كلام دون اتصال بـ 30 لغة، بما فيها الصينية الممزوجة بالإنجليزية واللهجات الصينية.
- دفعات JSON، وعدة نسخ مع حفظ قيم seed، وتحقق اختياري عبر Whisper.
- WAV وMP3 افتراضيًا، مع OGG والصوت الخام ومعاينة HTML اختياريًا.

## التثبيت

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

أو اطلب ذلك من الوكيل.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

لمشروع واحد فقط، انسخ المستودع إلى `.claude/skills/voxcpm2-tts` أو `.agents/skills/voxcpm2-tts` داخل المشروع. أعد تشغيل الوكيل عند الحاجة.

يتطلب Linux x86-64 أو macOS وPython 3.9+ مع `git` و`cmake` و`ffmpeg`. ثبّت OpenCC للصينية. راجع [متطلبات الواجهة الخلفية](../references/hardware.md) و[Windows عبر WSL2](../references/hardware.md#windows-via-wsl2) و[أوامر تثبيت OpenCC](../references/troubleshooting.md).

## الاستخدام

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex (متاح أيضًا من `/skills`)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### أو اطلب ذلك بكلماتك

```
اقرأ هذه الجملة بصوت رجل هادئ: "تُفتح البوابة عند الفجر."
استنسخ صوتي من me.wav وقل "شكرًا على اللعب!"
أعطني 3 نسخ من تحية صاحب المتجر، بصيغة ogg لـ Godot
اقرأ كل الجمل في dialogue.json باستخدام VoxCPM2 وتحقق من كل كلمة
```

| الأمر الفرعي | الوظيفة |
|---|---|
| `doctor` | يفحص النظام وGPU والأدوات والإصدارات المثبتة دون تغيير شيء |
| `setup` | يخطط للبناء والتنزيل ثم يثبّت بعد الموافقة |
| `say` | يقرأ بالصوت الافتراضي |
| `design` | يقرأ بصوت أو لهجة تصفها |
| `clone` | يقرأ بصوت تسجيل يحق لك استخدامه |
| `codex-rule` | يطبع [قاعدة Codex للوصول إلى GPU](../references/troubleshooting.md#gpu_not_visible) |

تُحفظ المخرجات في `./voxcpm2-tts-output/<time>-<name>/` داخل مشروعك. راجع [أمثلة CLI](../references/pitfalls.md#cli-examples).

## العتاد

يعمل Vulkan على بطاقات Intel وAMD، بما فيها المدمجة. يتطلب CUDA بطاقة NVIDIA. يتوفر أيضًا إصدار للمعالج المركزي. على macOS (Apple Silicon أو Intel) يعمل audio.cpp عبر Metal. [قياسات الأداء والتخزين](../references/hardware.md)

## ما لا يستطيع فعله

قد يخطئ VoxCPM2 في نطق الكلمات، وقد يتغير الصوت المصمم بين نسخة وأخرى، وقد ينقل لكنة المتحدث المرجعي إلى لغة أخرى. [المشكلات الشائعة وحلولها](../references/pitfalls.md)

## مقالات ذات صلة

- تجربة النموذج: [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning)
- مقارنة الأصوات المدمجة في TTS: [أصوات جاهزة: مقارنة 12 نموذجًا مفتوح المصدر لتحويل النص إلى كلام](https://terryl.in/ar/blog/open-source-tts-builtin-voices)
- مقارنة استنساخ الصوت: [استنساخ الصوت مجانًا: جرّبت 11 نموذجًا مفتوح المصدر](https://terryl.in/ar/blog/open-source-tts-voice-cloning)

## مستودعات ذات صلة

| المستودع | النموذج | مقال التجربة |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS لاستنساخ الصوت: اختبار النطق بالصينية والإنجليزية](https://terryl.in/ar/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning) |

## الترخيص

الـ skill مرخص بـ [MIT](../LICENSE). VoxCPM2 مرخص بـ [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE) ويسمح بالاستخدام التجاري. راجع [تفاصيل الترخيص](../references/license.md).

## المزيد من المؤلف

[أدوات الذكاء الاصطناعي لتطوير الألعاب بـ 15 لغة](https://terryl.in/ar/blog)
