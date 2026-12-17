# How much is the kite?

After downloading the repository, open [index.html](index.html) in a browser. Choose **Play 30s** for a silent, captioned preview. To work it out yourself, use **Search “kite”** and the button that replaces it. Everything runs offline.

This is a worked [episode plan](../../templates/episode-plan.md) for a beginner building a word search. The shop and all three notes are fictional. The browser runs the search. There is no model, account or recording.

## Try two openings

Look at the first frame. The price question sits above a note that says “The kite is on shelf 4.” Keep that picture still and read each line separately.

| Take | First words |
| --- | --- |
| A | How much is the kite? |
| B | I asked for a price. I got a shelf. |

Before reading on, write the answer you expect from each opening. Would a viewer be waiting for a number, an explanation, or both?

## Check the proof

The first matching note gives a location. To quote a price, find a note that ties **the right item** to **a cost**.

| Action | Evidence to read | What you can say |
| --- | --- | --- |
| Search “kite” | 1 · The kite is on shelf 4. | The first match tells us where to look. |
| Read note 2 | 2 · The pinwheel costs $3. | The price belongs to a different toy. |
| Read note 3 | 3 · The kite costs $8. | The kite costs $8. Check both the item and the amount in that line. |
| Hide note 3 | Only notes 1 and 2 remain. | **Price unknown.** You can still find the kite. |
| Restore note 3 | The price should return to $8. | Removing and restoring one note changes the answer. |

The demo reads the visible notes in order. It matches the whole word *kite*, ignoring case. It accepts a price only in the form “The kite costs $8.” with a whole-dollar amount. This narrow rule fits these three sentences. Other wording or conflicting prices need a different check.

**We picked A** because it gives the viewer a specific thing to look for before the search starts. B puts the shelf joke first. Both use the same ending, “Without that note, we know where it is. We still don't know what it costs.” The choice is an editorial judgment. We have no viewer results.

## Rehearse and check a cut

1. Open the [six-beat script](script.md) and the example in [Studio](../../studio/index.html). Say it once with the clicks. Give the viewer time to read note 3 before hiding it. The 30 seconds belong to this preview. Keep a longer take if the proof needs it.
2. Record your own screen and voice if you want a cut. Start with **Reset**. Use the manual steps and frame the question, notes and result. Leave room for captions below the result. Try the voice alone first.
3. Check [captions.srt](captions.srt) from the repository root with the command below. These nine cues follow the preview. Retime them to the actual recording.

```sh
python tools/check_cut.py examples/word-search/captions.srt --duration 30
```

Expect nine blocks and zero errors. Then check a real export on a phone. Muted, can you tell what **4**, **$3** and **$8** each refer to? With sound, can you hear the whole last sentence? If the captions cover the answer, move them and replay B05–B06. Keep [review notes](../../templates/edit-review.md) private.

## Decide what to do next

This example ends at rehearsal. A real release still needs a reviewed export, a destination and approval. For a small comprehension test, pause after hiding note 3 and ask someone what price they can defend. If they choose $3, try holding the word *pinwheel* longer on the next cut.

For a separate exercise, run `python tools/compare.py --demo` from the repository root. Its four fictional posts vary the first picture and keep the voice fixed. They tell us nothing about which kite line a viewer would prefer. [Publishing and measurement](../../docs/publishing.md) explains how to compare your own results.

[Start a new project](../../README.md) · [Writing](../../docs/research-and-writing.md) · [Editing](../../docs/editing.md)
