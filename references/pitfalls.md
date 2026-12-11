# Generation

## CLI examples

Set `skill_dir` to the absolute path of the folder containing `SKILL.md`.

```bash
python3 "$skill_dir/scripts/voxcpm2_tts.py" say --text "Welcome." --name intro --request "Read this line" --n 2 --lang en
python3 "$skill_dir/scripts/voxcpm2_tts.py" design --voice "Deep, husky voice" --text "Welcome." --name innkeeper
python3 "$skill_dir/scripts/voxcpm2_tts.py" clone --ref me.wav --ref-text "My exact transcript." --text "Welcome." --name intro
python3 "$skill_dir/scripts/voxcpm2_tts.py" clone --ref me.wav --style "happy, excited tone" --text "Welcome." --name intro
python3 "$skill_dir/scripts/voxcpm2_tts.py" say --jobs lines.json --name dialogue --n 3 --verify
```

Supply `--text`, `--text-file`, or `--jobs`. `--request` saves the user's wording in the manifest. `--seed` reproduces a take with the same settings. Seeds are random by default and count up from an explicit seed for multiple takes. `--dry-run` prints the audio.cpp commands and exact text sent without generating audio. See each subcommand's `--help` for all options.

## Text and pronunciation

- OpenCC converts `zh` and `yue` text, as well as voice descriptions, styles and reference transcripts, to Simplified. `--keep-traditional` disables conversion. Of 20 mixed Chinese-English lines, 14 were fully correct with Traditional and 15 with Simplified. Traditional misreads included 週末, 下週, 我習慣 and 相機. With Simplified, only English words were misread.
- English misses included CLI, Midjourney, Cloudflare Workers ("Walkers"), Docker ("Socker") and "fix" ("fake", default voice). Try another seed or respell abbreviations (`C L I`).
- Dialect examples include `--voice "粤语"`, `--voice "四川话"` and `--voice "闽南话"`. With Hokkien text, the words were correct but the accent sounded unnatural.
- For voice design, generate 1 to 3 takes and pick one.

## Cloning

- Use 3 to 10 seconds of clean speech from one speaker (6 to 8 seconds works well). Avoid music, noise and long silences. WAV is preferred. MP3 and M4A work too. ffmpeg converts the reference to mono WAV.
- An exact `--ref-text` gives the closest match (ultimate clone). The script passes audio.cpp `--reference-text` with `--request-option ultimate_clone=true`. The transcript flag alone silently falls back to controllable cloning.
- A reference alone uses controllable cloning. `--style` also uses this mode, drops the transcript and prefixes a direction in parentheses, such as `(开心，兴奋的语气)` or `(happy, excited tone)`. Happy comes through clearly. Sadness is subtle.
- Use a reference from a native speaker of the target language. A Chinese reference can carry its accent into other languages.

## Batches

`--jobs` takes a JSON array such as `[{"id": "intro-01", "text": "...", "lang": "zh"}]`. Each job needs `text`. A job can override `--lang`, and can supply `voice` for design or `style` for clone (`instruct` also works). Without a language override, detection checks Japanese, Korean, then Chinese and falls back to English. Set `--lang` for other languages.

Newlines within a job become spaces. audio.cpp loads the model once per take for each group of jobs that shares one set of audio.cpp arguments.

## Output

`<time>-<name>/` contains `<id>-seed<seed>.wav`, MP3 by default, optional OGG, raw model audio in `raw/`, and an `index.html` preview when a take succeeds. `manifest.json` records the text sent, voice or reference, seeds, model, backend and timings. `--out-dir` overrides the output parent.

Post-processing trims silence at −45 dB, adds a 30 ms fade-out and normalizes to −16 LUFS with a −1.5 dB true peak. It preserves the model's 48 kHz sample rate. Without ffmpeg or with `--no-post`, only raw WAV audio is kept.

## Verification

`--verify` uses Whisper to report errors in words or, for Chinese with pypinyin, toneless pinyin. Zero means the tokens match. Ask the user to listen for tones and polyphonic misreads that transcription can miss. Regenerate wrong takes and takes with excess noise or silence using another seed. Excessive length appears as `LONG` in the CLI and `check_length` in the manifest.
