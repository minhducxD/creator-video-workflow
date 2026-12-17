# Creator video workflow

Take a video from a checked source through scripting, rehearsal, editing and release, then use what viewers did to plan the next test.

**How much is the kite?** The first note says it’s on shelf 4. You have a search result, but do you have an answer? Try the lesson with just a browser, then follow the same steps with your own footage.

![Creator Studio compares two spoken openings beside the same illustrated kite, shelf note and ending.](docs/studio-preview.png)

## Try it in five minutes

[Download the ZIP](https://github.com/minhducxD/creator-video-workflow/archive/refs/heads/main.zip) or choose **Code → Download ZIP** on GitHub. Extract the folder and open the HTML files from your computer. GitHub’s file view shows their source code.

1. Open [`examples/word-search/index.html`](examples/word-search/index.html) and choose **Play 30s**. Watch the silent, captioned lesson. Which note supplies the price? What can you still say when it disappears?
2. Open [`studio/index.html`](studio/index.html) in a second tab. Read both openings with the question and the shelf note on screen. Change only the spoken line. Choose the one that makes you want to see the ending.
3. Choose **Rehearse A** or **Rehearse B**, then **Start read**. Read aloud and advance once per beat. After **Finish read**, check whether the fastest passage gives viewers enough time to read the screen. **Save notes** before leaving. The other opening and your video stay out of the download.

[See the worked example](examples/word-search/README.md) · [Read the script](examples/word-search/script.md) · [Check the captions](examples/word-search/captions.srt)

## Make your own video

Keep this folder intact. Create a separate private folder beside it for your plans, original recordings, exports and results. Copy [the episode plan](templates/episode-plan.md) there and use the same beat IDs from the first line through the final cut. Start at the stage you need.

| I want to… | Open |
| --- | --- |
| Choose the right amount of planning | [Workflow and skill map](docs/overview.md) |
| Turn an observation into a script | [Research and writing](docs/research-and-writing.md) |
| Check picture, speech, captions and sound | [Editing guide](docs/editing.md) |
| Approve one version and learn from it | [Publishing and measurement](docs/publishing.md) |
| Use an assistant with the whole folder | [Setup](docs/setup.md) · [Main skill](SKILL.md) |

Use your own recorder and editor. For **Review cut**, try desktop Chrome with a local MP4. If the browser cannot play it, watch in a local player and type the times into your review notes. The browser tools stay local and have no rendering, upload or account connection.

## Optional checks

From the extracted repository root, run these with Python 3.10 or newer. The example commands use only the standard library.

```sh
python -B tools/check_workflow.py
python -B tools/check_cut.py examples/word-search/captions.srt --duration 30
python -B tools/compare.py --demo
python -B -m unittest discover -s tests
```

The first command checks the kit. The second checks a rehearsal caption file. The third uses four fictional posts to show how to decide what to retest. The last runs the test suite. Use `python3` or `py -3` if that is how you launch Python. Optional checks on your own video use `ffprobe`, as described in the [editing guide](docs/editing.md).

[What the audit found](docs/audit.md) · [Research credits and limits](docs/credits.md)
