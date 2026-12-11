# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

OpenBMB'nin VoxCPM2 modeliyle [audio.cpp](https://github.com/0xShug0/audio.cpp) üzerinden yerelde metinden konuşma üreten resmî olmayan bir Claude Code ve Codex skill'i.

## Neler yapar

- Varsayılan ses, ses tasarımı ve klonlama; isteğe bağlı stil ya da birebir transkript.
- Karışık Çince-İngilizce ve Çince lehçeler dahil 30 dilde çevrimdışı konuşma.
- JSON toplu işler, seed'leri kaydedilen birden fazla çekim ve isteğe bağlı Whisper kontrolü.
- Varsayılan olarak WAV ve MP3; isteğe bağlı OGG, ham ses ve HTML önizleme.

## Kurulum

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

Ya da ajanınızdan isteyin.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

Tek bir proje için projenin içindeki `.claude/skills/voxcpm2-tts` veya `.agents/skills/voxcpm2-tts` klasörüne clone edin. Gerekirse ajanı yeniden başlatın.

Linux x86-64 veya macOS üzerinde Python 3.9+ ile `git`, `cmake` ve `ffmpeg` gerekir. Çince için OpenCC kurun. [Arka uç gereksinimleri](../references/hardware.md), [WSL2 ile Windows](../references/hardware.md#windows-via-wsl2) ve [OpenCC kurulum komutları](../references/troubleshooting.md) sayfalarına bakın.

## Kullanım

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex (`/skills` üzerinden de kullanılabilir)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### Ya da sadece söyleyin

```
Bu repliği sakin bir erkek sesiyle oku: "Kapı şafakta açılır."
me.wav'dan sesimi klonla ve "Oynadığın için teşekkürler!" de
Dükkâncının selamlamasından 3 versiyon ver, Godot için ogg olarak
dialogue.json'daki tüm replikleri VoxCPM2 ile seslendir ve her kelimeyi kontrol et
```

| Alt komut | Ne yapar |
|---|---|
| `doctor` | Sistemi, GPU'yu, araçları ve kurulu derlemeleri değişiklik yapmadan kontrol eder |
| `setup` | Derleme ve indirme planını çıkarır, onaydan sonra kurar |
| `say` | Varsayılan sesle okur |
| `design` | Tarif ettiğiniz bir ses veya lehçeyle okur |
| `clone` | Kullanma hakkına sahip olduğunuz bir kaydın sesiyle okur |
| `codex-rule` | [GPU erişimi için bir Codex kuralı](../references/troubleshooting.md#gpu_not_visible) yazdırır |

Çıktı projenizdeki `./voxcpm2-tts-output/<time>-<name>/` klasörüne gider. [CLI örneklerine](../references/pitfalls.md#cli-examples) bakın.

## Donanım

Vulkan, dahili GPU'lar dahil Intel ve AMD GPU'larda çalışır. CUDA için NVIDIA gerekir. CPU derlemesi de vardır. macOS'ta (Apple Silicon veya Intel) audio.cpp Metal ile çalışır. [Benchmark ve depolama](../references/hardware.md)

## Neler yapamaz

VoxCPM2 kelimeleri yanlış telaffuz edebilir, tasarlanan sesi çekimler arasında değiştirebilir ve referans konuşmacının aksanını başka bir dile taşıyabilir. [Tuzaklar ve çözümler](../references/pitfalls.md)

## İlgili yazılar

- Model testi: [Ses klonlama testinde VoxCPM2 plaza dilini okuyabiliyor mu?](https://terryl.in/tr/blog/voxcpm2-voice-cloning)
- TTS yerleşik ses karşılaştırması: [Ücretsiz metin seslendirme: 12 açık kaynak TTS’de yerleşik ses](https://terryl.in/tr/blog/open-source-tts-builtin-voices)
- Ses klonlama karşılaştırması: [11 açık kaynaklı modelle ses klonlama: Türkçe ve İngilizce testi](https://terryl.in/tr/blog/open-source-tts-voice-cloning)

## İlgili depolar

| Depo | Model | Test yazısı |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [Ses klonlama testinde VoxCPM2 plaza dilini okuyabiliyor mu?](https://terryl.in/tr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Ücretsiz yapay zeka seslendirme: Kokoro TTS ile oyun sesi](https://terryl.in/tr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS ile ses klonlama ve tek cümleyle ses tasarımı](https://terryl.in/tr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 ile harici GPU olmadan ses klonlama](https://terryl.in/tr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: ücretsiz yapay zekâ ile ses klonlama, CPU'da bile](https://terryl.in/tr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS ses klonlama: Intel GPU ile cümle başına ~8 sn](https://terryl.in/tr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS ile ücretsiz ses klonlama: dizüstü CPU yeterli](https://terryl.in/tr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS ile ses klonlama: İngilizce test sonuçları](https://terryl.in/tr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 ile ses klonlama: ticari kullanım da ücretsiz](https://terryl.in/tr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ile 600 dilde ses klonlama: ticari olmayan TTS](https://terryl.in/tr/blog/omnivoice-voice-cloning) |

## Lisans

Skill [MIT](../LICENSE) lisanslıdır. VoxCPM2 [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE) lisanslıdır ve ticari kullanıma izin verir. [Lisans ayrıntılarına](../references/license.md) bakın.

## Yazarın diğer yazıları

[Oyun geliştirme için yapay zekâ araçları, 15 dilde](https://terryl.in/tr/blog)
