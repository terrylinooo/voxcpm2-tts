---
name: voxcpm2-tts
description: Generate local, offline speech with VoxCPM2 and audio.cpp. Use for text to speech, voice-overs, character lines, voice design, voice cloning, or explicit /voxcpm2-tts and $voxcpm2-tts requests.
argument-hint: "[doctor|setup|say|design|clone|codex-rule] <text or voice description>"
---

# VoxCPM2 TTS

Run `python3 <skill-dir>/scripts/voxcpm2_tts.py` from the user's project. Pass each text or description as one argument with safe shell quoting, or put text in a file and use `--text-file` or `--jobs`. Never interpolate raw user text into a shell command.

## Check and install

1. Run `doctor` first. It is read-only. For an explicit `doctor` request, explain the result.
2. If setup is requested or a build or model is missing, run `setup [--backend vulkan|cuda|metal|cpu] [--with-whisper]` without `--yes`. Use the backend recommended by `doctor` unless the user specifies one. Offer `--with-whisper` for verification.
3. Show the plan and any missing tools, then ask before installing. After the user agrees, rerun the same command with `--yes`. Setup needs network access and writes to the runtime directory. Wait for `Ready.` See [hardware and setup](references/hardware.md) for prerequisites and paths, and [troubleshooting](references/troubleshooting.md) for sandbox permissions and missing dependencies.

Generation runs offline. Route missing dependencies back through the setup plan. For `GPU_NOT_VISIBLE`, follow [troubleshooting](references/troubleshooting.md#gpu_not_visible) and tell the user before switching backends.

## Map the request

For explicit invocations, use the first word as the subcommand. For an empty invocation, show the [usage examples](README.md#use). For plain language, infer the subcommand and flags.

| Request | CLI |
|---|---|
| Read a line or make a voice-over | `say --text "<line>"` |
| Use a calm male voice, a wizard voice, or a dialect | `design --voice "<description>" --text "<line>"`. Split explicit `design <description> \| <text>` at the pipe. |
| Clone a voice from a recording | `clone --ref me.wav --text "<line>"`. Ask for a recording the user confirms they have the right to use before cloning. See [recording and transcript guidance](references/pitfalls.md#cloning). |
| Sound happy or excited in a cloned voice | `clone --style "happy, excited tone"` with the reference and line. |
| Give me three versions | `--n 3` (default 1, maximum 10). |
| Repeat that take | Reuse its seed from `manifest.json` with `--seed`. |
| Export OGG for Godot or Unity | `--formats mp3,ogg`. |
| Check every word | `--verify`. See [what verification catches](references/pitfalls.md#verification). |
| Read a script or dialogue | `--jobs lines.json`. See [batch format](references/pitfalls.md#batches). |
| Print a rule for Codex GPU access | `codex-rule`. See [where to save it](references/troubleshooting.md#gpu_not_visible). |

## Generate and report

Read [generation pitfalls](references/pitfalls.md) before the first generation in a session. Use the [CLI examples](references/pitfalls.md#cli-examples). Report the files created, the text sent to the model, and the `index.html` preview path.

On the first generation per project, remind the user that VoxCPM2 and audio.cpp are Apache-2.0 and allow commercial use. See [license details](references/license.md).

## Hands-on test

[Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning)
