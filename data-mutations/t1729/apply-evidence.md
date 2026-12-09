# t/1729: entity_mentions.json rebuild

Run: `Update-EntityMentionIndex` (default paths, status approved) at 14:12 to 16:05 EST on data main 035fe622 with the module at ai-triad-research main 4014ee0e1 (includes #6455, #6460). The run took 1 h 53 min.

| | before (main 035fe622) | after |
|---|---|---|
| containers | 2,563 | 2,977 (2,934 built here + 43 `node:*` kept verbatim) |
| mentions | 4,150 | 5,074 |
| entities with a mention | 364 | 399 |
| mentions of the 61 new entities (ent-468..528) | 0 | 447 on 39 of the 61 |
| SAF (ent-161 Second Amendment Foundation) | 2 | 2 (both the full name "Second Amendment Foundation") |
| C4 (ent-411) | 16 | 13 (all quotes "C4") |

- Containers: 10 removed (summary key points or claims no longer in the landed summaries), 424 added (376 summary, 48 evidence-index), 357 changed, 2,196 identical. The 43 `node:*` containers are identical.
- Entities with fewer mentions: 5. C4 16 -> 13, and four `proposed` entities that the previous file had indexed (its `indexed_status` was approved + proposed) and this approved-only build does not: ent-388 Watson 4 -> 0, ent-431 Kaplan 4 -> 0, ent-466 Jared Polis 3 -> 0, ent-432 Bennett 2 -> 0 (13 mentions). If proposed entities should stay indexed the file needs a rebuild with `-Status approved,proposed` (about two hours).
- Top new-entity mentions: FTC 101, AI Security Institute 87, FDA 34, PCAOB 28, DMCA 23, MIRI 15, NRC 13, FCC 10.
- Existing entities mostly gain mentions from the 424 new containers (Gemini 83 -> 158, Claude 255 -> 297, GPT-5 74 -> 108).
- The SAF false-positive class (the saf-* node ids matching the SAF alias) does not appear in the before data either (both SAF mentions were already the full name), so the change shows no SAF drop; C4 dropped by 3.
- Byte checks on the committed blob: no CRLF; PowerShell writer round-trip byte-identical; only entity_mentions.json differs from main.
