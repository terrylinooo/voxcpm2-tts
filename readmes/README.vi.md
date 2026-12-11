# voxcpm2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

Skill không chính thức cho Claude Code và Codex, chuyển văn bản thành giọng nói ngay trên máy bằng VoxCPM2 của OpenBMB qua [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Tính năng

- Giọng mặc định, thiết kế giọng và nhân bản giọng, có thể thêm phong cách hoặc bản ghi chính xác.
- Tạo giọng nói ngoại tuyến cho 30 ngôn ngữ, gồm cả câu trộn tiếng Trung với tiếng Anh và phương ngữ tiếng Trung.
- Xử lý hàng loạt bằng JSON, nhiều bản thu có lưu seed và kiểm tra bằng Whisper (tùy chọn).
- Mặc định xuất WAV và MP3, tùy chọn OGG, âm thanh thô và trang nghe thử HTML.

## Cài đặt

Claude Code

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.claude/skills/voxcpm2-tts
```

Codex

```
git clone https://github.com/terrylinooo/voxcpm2-tts ~/.agents/skills/voxcpm2-tts
```

Hoặc nhờ agent cài.

```
Install this skill: https://github.com/terrylinooo/voxcpm2-tts
```

Nếu chỉ dùng cho một dự án, clone vào `.claude/skills/voxcpm2-tts` hoặc `.agents/skills/voxcpm2-tts` trong dự án. Khởi động lại agent nếu cần.

Cần Linux x86-64 hoặc macOS và Python 3.9+ cùng `git`, `cmake` và `ffmpeg`. Cài OpenCC cho tiếng Trung. Xem [yêu cầu backend](../references/hardware.md), [Windows qua WSL2](../references/hardware.md#windows-via-wsl2) và [lệnh cài OpenCC](../references/troubleshooting.md).

## Cách dùng

Claude Code

```
/voxcpm2-tts doctor
/voxcpm2-tts setup
/voxcpm2-tts say Welcome to the lunar base.
/voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/voxcpm2-tts clone Our game launches next week.
/voxcpm2-tts say 週末我帶著相機去海邊散步。, 3 versions
```

Codex (cũng có trong `/skills`)

```
$voxcpm2-tts doctor
$voxcpm2-tts setup
$voxcpm2-tts say Welcome to the lunar base.
$voxcpm2-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$voxcpm2-tts clone Our game launches next week.
```

### Hoặc chỉ cần nói

```
Đọc câu này bằng giọng nam điềm tĩnh: "Cổng thành mở lúc bình minh."
Nhân bản giọng tôi từ me.wav và nói "Cảm ơn bạn đã chơi!"
Cho tôi 3 phiên bản lời chào của chủ tiệm, xuất ogg cho Godot
Lồng tiếng mọi câu trong dialogue.json bằng VoxCPM2 và kiểm tra từng từ
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Kiểm tra hệ thống, GPU, công cụ và bản build đã cài mà không thay đổi gì |
| `setup` | Lập kế hoạch build và tải xuống, cài sau khi được duyệt |
| `say` | Đọc bằng giọng mặc định |
| `design` | Đọc bằng giọng hoặc phương ngữ bạn mô tả |
| `clone` | Đọc bằng giọng trong bản ghi âm bạn có quyền sử dụng |
| `codex-rule` | In ra [quy tắc Codex để truy cập GPU](../references/troubleshooting.md#gpu_not_visible) |

Kết quả lưu ở `./voxcpm2-tts-output/<time>-<name>/` trong dự án. Xem [ví dụ CLI](../references/pitfalls.md#cli-examples).

## Phần cứng

Vulkan chạy trên GPU Intel và AMD, kể cả GPU tích hợp. CUDA cần NVIDIA. Cũng có bản build cho CPU. Trên macOS (Apple Silicon hoặc Intel), audio.cpp chạy bằng Metal. [Benchmark và dung lượng lưu trữ](../references/hardware.md)

## Những gì không làm được

VoxCPM2 có thể đọc sai từ, khiến giọng thiết kế khác nhau giữa các bản thu và mang giọng địa phương của người nói mẫu sang ngôn ngữ khác. [Lỗi thường gặp và cách khắc phục](../references/pitfalls.md)

## Bài viết liên quan

- Thử nghiệm mô hình: [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning)
- So sánh giọng có sẵn của TTS: [12 mô hình TTS mã nguồn mở: so sánh giọng đọc có sẵn](https://terryl.in/vi/blog/open-source-tts-builtin-voices)
- So sánh nhân bản giọng nói: [Thử nhân bản giọng nói bằng AI với 11 mô hình TTS mã nguồn mở](https://terryl.in/vi/blog/open-source-tts-voice-cloning)

## Repo liên quan

| Repo | Mô hình | Bài thử nghiệm |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) ⭐ | VoxCPM2 | [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning) |

## Giấy phép

Skill dùng giấy phép [MIT](../LICENSE). VoxCPM2 dùng [Apache-2.0](https://github.com/OpenBMB/VoxCPM/blob/main/LICENSE) và cho phép dùng thương mại. Xem [chi tiết giấy phép](../references/license.md).

## Thêm từ tác giả

[Công cụ AI cho phát triển game, viết bằng 15 ngôn ngữ](https://terryl.in/vi/blog)
