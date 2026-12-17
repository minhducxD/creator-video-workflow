# Research credits

Thanks to [hieudung123 and the Viral AI Video Skill contributors](https://github.com/hieudung123/viral-ai-video-skill/tree/1c95c2b62d1474b11fc9fb40e4425484ab4eb4df) for sharing their research on AI videos. These links point to the version reviewed, commit `1c95c2b`. The workflow here is an independent implementation. You can use the example offline without installing that project.

| Idea from the research | How to try it here |
| --- | --- |
| [Vary the opening while holding the demonstration steady](https://github.com/hieudung123/viral-ai-video-skill/blob/1c95c2b62d1474b11fc9fb40e4425484ab4eb4df/references/DISTRIBUTION_AND_ANALYTICS_LOOP.md#L44-L49) | Read two openings privately. Ask what each makes a listener expect, then show the same ending. Keep the line the footage can answer. |
| [Set up a readable screen before recording](https://github.com/hieudung123/viral-ai-video-skill/blob/1c95c2b62d1474b11fc9fb40e4425484ab4eb4df/references/SCREEN_DEMO_READABILITY_GUIDE.md#L7-L27) | Try the longest reply, including a failure message, at the intended crop. Look for the input, the action and the last word on a phone. |
| [Inspect changes in a retention graph](https://github.com/hieudung123/viral-ai-video-skill/blob/1c95c2b62d1474b11fc9fb40e4425484ab4eb4df/references/RETENTION_GRAPH_DIAGNOSTICS.md#L7-L16) | Replay the preceding line and the exact frame. A spike could mean a useful replay, confusion or a skip forward. Write down competing explanations before choosing one change. |

## What the evidence supports

The [release notes](https://github.com/hieudung123/viral-ai-video-skill/blob/1c95c2b62d1474b11fc9fb40e4425484ab4eb4df/CHANGELOG.md#L5-L12) describe a subset of guides updated to 349 videos. Other sections still refer to 325. The reviewed tree did not include video-level observations needed to reproduce the reported comparisons. Treat the findings as prompts for your own tests. The [opening generator](https://github.com/hieudung123/viral-ai-video-skill/blob/1c95c2b62d1474b11fc9fb40e4425484ab4eb4df/scripts/hook_ab_matrix.py#L102-L132) can supply a time saving when a measurement is missing. Write numbers only after observing them in your own demonstration.

The example, templates, skills and utilities in this repository were written for this edition. It bundles no upstream code, guides, fonts, recordings or research dataset. No license grant is included. Ask the relevant creator before redistributing or adapting material when permission is unclear.

[Try the exercise](../examples/word-search/README.md) · [Workflow audit](audit.md) · [Start here](../README.md)
