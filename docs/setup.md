# Start locally

Download the full repository as a ZIP and extract it, or clone it. Find the folder containing both [SKILL.md](../SKILL.md) and [studio/index.html](../studio/index.html). Keep that folder together when moving or sharing it. Its name can change. You can start with a browser and a text editor. No paid tools or global skill installation are required.

## Try one exercise without an account

1. Open `examples/word-search/index.html` from your extracted folder in a browser. Run the search for **kite**. Which note tells you where it is, and which one proves the price?
2. Open `studio/index.html` from the same folder. Studio starts with the example. Try both spoken openings over the same picture, choose one and rehearse aloud. Compare your timings with the [example script](../examples/word-search/script.md). Which line needs more time?
3. For your own episode, make a folder called `private` **beside** the extracted folder. Copy the [episode plan](../templates/episode-plan.md) into a project there. Keep originals, versions, exports and review notes there. Choose another private location if the parent folder is shared or tracked.

Studio keeps the selected opening and the last line separate. To reconstruct this rehearsal, use B01 and B06 in **Compare openings** and paste only B02 through B05 into **Middle beats** in **Rehearse**. Leave a blank line between beats. Choose **Save notes** before closing the tab.

You can use the documents and browser tools offline. Open the local HTML files after extraction. A repository hosting page may show just the HTML source. Share the clean workflow folder separately from your personal work.

## Use an assistant that can read local files

Open the extracted workflow folder as the assistant's working directory. Try this read-only request first.

> Read `./SKILL.md` and follow its local links for this task. Use `./examples/word-search/script.md`. Compare two spoken openings with the same picture and ending. What would a listener expect from each? Reply in chat only. Leave the files unchanged.

For your own work, point to the actual project and grant only the access it needs. If you keep a project called `kite` in `../private/`, try this request.

> Follow `./SKILL.md`. Read `../private/kite/episode-plan.md` and draft a spoken script with matching pictures. Keep the beat IDs. Put the draft in chat and flag claims that need a source. Stop before publishing.

If your assistant starts elsewhere, give it the full local path to the root `SKILL.md`. If it cannot read a private file, share only the relevant excerpt you are comfortable sending. Check how your assistant handles data before sharing sensitive material. The local instructions work without automatic skill discovery. Copying an individual skill file breaks its links to the rest of the kit.

## Optional check with Python

Use Python 3.10 or newer. No extra packages are needed. From the extracted workflow folder, run

```sh
python -B tools/check_workflow.py
```

Use `python3` or `py -3` if that is how you normally start Python. From another directory, give Python the path to the script, quoting it if it contains spaces. The checker locates the package from its own file.

A successful check counts core files and skill routes. It reads the kit locally, checks the skill names and follows the file links in those guides. It skips external links and does not run the linked tools. If a check fails, extract a fresh complete copy into a separate folder. Keep your private projects where they are. The checker cannot judge a take, confirm music rights or approve a post.

To run the tool tests from the workflow folder, use `python -B -m unittest discover -s tests`. For the whole production process, see the [workflow overview](overview.md).
