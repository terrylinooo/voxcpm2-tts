# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

Skill tidak resmi untuk Claude Code dan Codex untuk text-to-speech lokal dengan VoxCPM2 dari OpenBMB melalui [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Fitur

- Suara bawaan, desain suara, dan kloning, dengan gaya opsional atau transkrip yang persis.
- Suara offline dalam 30 bahasa, termasuk campuran Mandarin-Inggris dan dialek Tionghoa.
- Batch JSON, beberapa take dengan seed tersimpan, dan pengecekan Whisper opsional.
- WAV dan MP3 secara default; OGG, audio mentah, dan pratinjau HTML opsional.

## Instalasi

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

Atau minta agen Anda.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

Untuk satu proyek saja, clone ke `.claude/skills/voxcpm2-tts` atau `.agents/skills/voxcpm2-tts` di dalam proyek. Mulai ulang agen bila perlu.

Gunakan Linux x86-64 atau macOS dan Python 3.9+ dengan `git`, `cmake`, dan `ffmpeg`. Pasang OpenCC untuk bahasa Mandarin. Lihat [kebutuhan backend](../references/hardware.md), [Windows lewat WSL2](../references/hardware.md#windows-via-wsl2), dan [perintah instalasi OpenCC](../references/troubleshooting.md).

## Cara pakai

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex (juga tersedia dari `/skills`)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### Atau cukup katakan

```
Bacakan kalimat ini dengan suara pria yang tenang: "Gerbang dibuka saat fajar."
Kloning suaraku dari me.wav dan ucapkan "Terima kasih sudah bermain!"
Buatkan 3 versi sapaan pemilik toko, dalam ogg untuk Godot
Isi suara semua baris di dialogue.json dengan VoxCPM2 dan periksa setiap kata
```

| Subperintah | Fungsi |
|---|---|
| `doctor` | Memeriksa sistem, GPU, alat, dan build terpasang tanpa mengubah apa pun |
| `setup` | Merencanakan build dan unduhan, lalu memasang setelah disetujui |
| `say` | Membaca dengan suara bawaan |
| `design` | Membaca dengan suara atau dialek yang Anda deskripsikan |
| `clone` | Membaca dengan suara dari rekaman yang boleh Anda gunakan |
| `codex-rule` | Mencetak [aturan Codex untuk akses GPU](../references/troubleshooting.md#gpu_not_visible) |

Hasil disimpan di `./voxcpm2-tts-output/<time>-<name>/` dalam proyek Anda. Lihat [contoh CLI](../references/pitfalls.md#cli-examples).

## Perangkat keras

Vulkan berjalan di GPU Intel dan AMD, termasuk GPU terintegrasi. CUDA membutuhkan NVIDIA. Build CPU juga tersedia. Di macOS (Apple Silicon atau Intel), audio.cpp berjalan dengan Metal. [Benchmark dan penyimpanan](../references/hardware.md)

## Yang tidak bisa dilakukan

VoxCPM2 bisa salah mengucapkan kata, membuat suara desain berubah antar-take, dan membawa aksen pembicara referensi ke bahasa lain. [Masalah umum dan solusinya](../references/pitfalls.md)

## Artikel terkait

- Uji model: [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning)
- Perbandingan suara bawaan TTS: [Menguji suara bawaan pada 12 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-builtin-voices)
- Perbandingan kloning suara: [Kloning suara AI: hasil uji 11 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-voice-cloning)

## Repo terkait

| Repo | Model | Artikel uji |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS untuk kloning suara dalam dua bahasa](https://terryl.in/id/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning) |

## Lisensi

Skill ini berlisensi [MIT](../LICENSE). VoxCPM2 berlisensi [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE) dan boleh dipakai secara komersial. Lihat [detail lisensi](../references/license.md).

## Lainnya dari penulis

[Alat AI untuk pengembangan game dalam 15 bahasa](https://terryl.in/id/blog)
