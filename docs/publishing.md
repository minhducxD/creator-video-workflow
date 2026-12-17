# From a reviewed cut to one useful test

Prepare a private [release record](../templates/release.md) for each revision. The kit works without a connected account. Its comparison tool reads local data and has no upload or analytics access.

## Hand off the exact cut

1. **Identify it.** Take the export, timed captions, cover and [review notes](../templates/edit-review.md) from the same revision. Record the file hash if available. Preserve the original export. Distinguish a technical check, a picture review and an actual listen.
2. **Make the promise specific.** Match the title and cover to the result shown. Check the crop, caption language, credits, permissions, privacy, disclosures and any resource a viewer is told to open. Flag unresolved items. Record a platform check separately from permission evidence.
3. **Record the creator's decision.** Include the exact account, version, copy, action, visibility and timing with a time zone. An instruction to upload a draft covers that action only. Leave an unspecified destination or visibility pending. If the creator already authorized that exact release, preserve the instruction. Bring material changes back for review.

## Reconcile a post

An authorized operator uses their own publishing tools. Confirm the account in view. Check prior receipts, existing posts and drafts for this account and video. Keep a separate record per destination. A completed release elsewhere can stay complete.

| What the operator can verify | What to record and do |
| --- | --- |
| Submission interrupted | Mark uncertain. Find the original item and resume it. Retry only after confirming that no item was created. |
| Upload accepted, processing or checks pending | Save the item identifier and the actual status. Leave publication unconfirmed. |
| A warning or restriction appears | Preserve the draft and record the issue. Refer the decision to the creator before changing the edit or disputing anything. |
| Private or scheduled | Capture actual visibility, scheduled time and zone where applicable. Verify later if requested. |
| Live | Read back the account, URL or item ID, publication time, visibility and title. Check captions, cover and links where possible. Document anything still unverified. |

Save distinct evidence files as each state changes, such as `01-processing` and `02-live`. Keep receipts, credentials and analytics out of the shared folder. Never put passwords, tokens or session data into the worksheet.

## Learn from one post

Use a private [lesson record](../templates/lesson.md). Record the native metric name, definition, source, publication time, observation time and distribution changes. A blank means unknown. Keep a reported zero. If all you have is a play count, leave accounts reached blank.

One confused viewer can give you a useful editing question. For example, if they repeat a number without knowing which note supports it, try holding the evidence on screen longer. Write down what would count against the idea. Keep the observation even if you never run a comparison.

## Compare four lessons

This optional exercise is separate from the [two private readings](../examples/word-search/README.md). There, you change one spoken line over the same picture. Here, four **fictional, distinct lessons** test an opening image. For each lesson, plan the same words for either treatment. A shows a question first. B shows the first search result. Only one version of each lesson is represented.

From the repository root, run the built-in example with Python 3.10 or newer.

```sh
python -B tools/compare.py --demo
```

The fictional target is at least **10% more accounts reached and 2 more total shares** in each pair. In pair one, A reaches 800 accounts and gets 4 shares. B reaches 920 and gets 7. In pair two, B has 1,500 reached and 12 shares against A's 1,000 and 10. B qualifies for a retest even though the second pair's shares per 1,000 reached fall from 10 to 8. That rate can prompt a question about usefulness. It does not decide this test.

### Set the plan before filming

- Choose a single change and two positive minimum gains that would matter to you. Record them in the private lesson. Keep the topic difficulty, duration, resource access, speech, cover treatment and distribution comparable. Use two matched pairs of distinct lessons in posting order **A, B, B, A**. Keep the planned assignments.
- For each lesson, write the expected result and reason. Ask a fresh viewer after one unaided play to explain what happened and why. Preserve the anonymous answer. Leave understanding unconfirmed if the answer is wrong or missing, coached or follows a replay.
- Use a common age target of 168 hours. Preserve each original snapshot. For each post take the closest reading within 162–174 hours inclusive. Use the same elapsed time to the minute within a pair for this tool. A reading at 162 hours compared with one at 174 can reward extra time. Unequal ages leave the decision open. Keep early observations separate.

### Use a private CSV

Create a private folder called `private` **beside** the extracted folder. Create a blank file once, fill its four rows in a spreadsheet or text editor, then run the second command with your planned gains. The example numbers are illustrative. Creation refuses to overwrite an existing file.

```sh
python -B tools/compare.py --template ../private/comparison.csv
python -B tools/compare.py ../private/comparison.csv --min-reach-pct 10 --min-shares 2
```

Keep the UTF-8, comma-separated header and row order. Use local codes in place of personal identifiers. Copy the raw values from the same source for each post.

| Columns | Enter |
| --- | --- |
| `pair`, `variant` | Keep the prefilled 1A, 1B, 2B, 2A order. |
| `post`, `lesson` | Four distinct post codes and four distinct lesson codes. Map each to its source privately. |
| `platform`, `account`, `format`, `mode` | Use consistent labels across the four posts. A change or mixed distribution keeps the decision open. |
| `published_at`, `observed_at` | Times to the minute with an offset, e.g. `2025-01-01T09:30+02:00` and `2025-01-08T09:30+02:00`. UTC times may end in `Z`. |
| `reach`, `shares` | Cumulative accounts reached and total shares at that age. Use whole digits, including 0 when reported. Leave unknowns empty. |
| `matched`, `understood` | Write `yes` only for a comparable post and a correct explanation respectively. Use `no` or a blank for failed or missing checks. Revisit both fields if inputs change. |

### Make one decision

For a hand calculation, divide the additional reach by the other post's reach in the same pair and multiply by 100. Subtract the other post's total shares from the candidate's shares. Try either direction. Use unrounded values. A diagnostic rate is 1,000 times shares divided by reach.

**Retest** only if the same version meets both minimums in both pairs and all checks pass. **Keep open** for a split result, a missed target, zero reach, missing data or a failed check. Malformed inputs give a command error. The tool cannot verify who watched, whether the lessons match, how the snapshots were selected or whether targets were fixed in advance.

Save the raw counts, thresholds, decision and one alternative explanation. Topic or timing could still explain a difference. Carry one proposed change into the next [episode plan](../templates/episode-plan.md). Preserve inconclusive runs without replacing posts, pooling pairs or adjusting targets.

[Back to the workflow](overview.md) · [Publishing skill](../skills/video-publish/SKILL.md)
