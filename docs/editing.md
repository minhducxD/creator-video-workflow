# From a take to a reviewable cut

Try one decision in the [kite demo](../examples/word-search/index.html). Search for **kite**. Imagine cutting away as soon as **4** appears. Could a viewer tell whether that number was a price? Hold the whole phrase **shelf 4** on screen. Later, keep the product and price together long enough to check them.

The [script](../examples/word-search/script.md) gives the price reveal 4.30 seconds, starting at 16.65. These are rehearsal times. After recording, find the actual words in the take and reset the timing.

## Build the cut in your editor

1. **Keep a way back.** Put your recordings and private project outside this kit. Duplicate the current timeline before revising. Keep previous caption corrections, clean audio and a versioned export. For a simple cut, a list of takes with source in/out times can be enough to reconstruct it.
2. **Cut the explanation first.** Use the [episode plan](../templates/episode-plan.md) to identify what someone must see and hear. Mark the best take for each beat. Keep the pause that lets a viewer find the shelf number. When trimming, cut in a quiet gap and play through both sides for clipped words.
3. **Check the picture with sound.** Try the most crowded moment before editing every scene. A static crop may explain a label. Use motion to show a change or point to a new detail. Let it settle before the viewer has to read. Keep captions clear of the evidence and the intended player's controls. Check the full moving shot for personal details.
4. **Finish from the current timeline.** Keep captions faithful to what remains audible. Label factual corrections separately. A changed cut can move every later mask, cue and subtitle. Check those timings again, then export the video and matching captions.

A quick cut may only need these steps and a playback pass. For a designed insert, test a few seconds with the actual layout and narration. For a longer lesson, test the recording setup, review each section, then watch the joined export. Keep decisions and exact timestamps in a private copy of the [edit review](../templates/edit-review.md).

## Compare the sound

Start with the recorded voice or performance. Play the same passage with and without music at the same dialogue level. Ask someone to repeat the key detail with the captions hidden. If they miss it, try lowering or removing the competing sound. Check the line that follows each change.

Use a recorded click if the action needs one and the take has none. Place the sharp part on the action. Keep sound effects on a separate track. Record the exact source, permission, credit, timing and listening status for each asset. A track permitted in a finished video may require separate permission to share its source file.

For a focused task, open the [audio review](../skills/audio-review/SKILL.md) or [sound effects](../skills/sound-effects/SKILL.md) guide.

## Check captions with Python

From the extracted kit folder, try the included rehearsal. Python 3.10 or newer is enough.

```sh
python -B tools/check_cut.py examples/word-search/captions.srt --duration 30
```

Expect **9 caption blocks, 0 errors, 0 reading prompts**. For your own export, replace the paths with your private files. Leave off both options to check the captions alone. If `ffprobe` is already available on your command path, `--video` reads the duration of a local MP4 or MOV and reports stored dimensions, average frame rate and audio stream count.

```sh
python -B tools/check_cut.py "../private/cut-v2.srt" --video "../private/cut-v2.mp4"
```

- The checker expects one UTF-8 SubRip track. Use consecutive numbers starting at 1, a timing line like `00:00:01,200 --> 00:00:03,000`, then caption text and a blank line between blocks. Use two digits for hours. Keep arrows out of the text.
- **ERROR** identifies a problem with this format, empty text, nonpositive timing, overlap, reversed order or an end beyond the supplied limit. Fix the timed source and export it again. A cue may start exactly when the previous one ends.
- **REVIEW** marks cues with more than two lines, less than 0.35 seconds on screen or over 20 characters per second. These are prompts for a reading test. The rough count includes spaces and punctuation and ignores common formatting tags. Language, line breaks and screen size matter. A missing audio stream also prompts a check.
- Exit codes are `0` for no caption errors, `1` for caption errors and `2` for an input or tool problem. If the probe is unavailable, use `--duration` with the export's length in seconds. The tool reads files and prints results. It never rewrites the captions.

## Review the exported file

Open the file in [Studio](../studio/index.html) or a player. Watch once muted at the intended size. Check that a first-time viewer can see what changed, read the essential detail and understand the ending. Then listen through every join and play the full export with captions. Spot-check names, numbers and the last caption against the audio. The Python check cannot assess wording, sync, intelligibility, rights or privacy.

Record a fix with its beat, export time and observable problem. For example, “B05, 17.2 s — the caption covers the price. Move it above the note and replay the reveal.” Label any checks you still owe. Keep the accepted version together with its matching captions and editable sources, then follow the [release guide](publishing.md) if publication is requested.
