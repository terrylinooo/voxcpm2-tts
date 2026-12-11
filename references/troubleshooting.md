# Troubleshooting

- **Missing build or model.** Use the [setup workflow](../SKILL.md#check-and-install), or set the [paths for an existing build and model](hardware.md#storage-and-overrides).
- **Vulkan build failure.** On Arch, run `pacman -S shaderc vulkan-headers vulkan-icd-loader`. On Ubuntu, run `apt install glslc libvulkan-dev`. With the LunarG SDK, set `VULKAN_SDK` so setup adds its `include`, `lib` and `bin` to the build environment.
- **Build fails after an audio.cpp update.** Set `audiocpp_dir` to the audio.cpp checkout. The skill was tested against `d09b2d78`. If the commit is missing from a shallow checkout, fetch history with `git -C "$audiocpp_dir" fetch --unshallow`. Run `git -C "$audiocpp_dir" checkout d09b2d78`, then repeat setup.
- **OpenCC is required.** Run `pip install opencc`, `pacman -S opencc` (Arch), `apt install opencc` (Ubuntu), or `brew install opencc` (macOS).
- **Wrong or mispronounced words.** See [pronunciation and verification](pitfalls.md#text-and-pronunciation).
- **Verification skipped or failed.** Plan `setup --with-whisper` and rerun with `--yes` after approval, or set `WHISPER_PYTHON` to a Python with faster-whisper. faster-whisper 1.2 needs `av<16`. Verification is offline and needs cached model weights.
- **Only WAV files.** Install ffmpeg for post-processing and compressed formats. Check whether `--no-post` was set.
- **Sandbox blocks setup.** Request permission for network and runtime writes, or give the user the exact `setup ... --yes` command to run in a terminal.

## GPU_NOT_VISIBLE

If the same GPU command works in a terminal, the agent's sandbox may be hiding the GPU. In Codex, approve running the same command outside the sandbox, or use an installed `--backend cpu` build.

For a persistent Codex rule, print it from the skill directory:

```bash
python3 scripts/voxcpm2_tts.py codex-rule
```

For a user-level Codex install, the command is:

```bash
python3 ~/.agents/skills/voxcpm2-tts/scripts/voxcpm2_tts.py codex-rule
```

Show the rule to the user. They can save it as `~/.codex/rules/voxcpm2-tts.rules` and restart Codex. It applies to this script.
