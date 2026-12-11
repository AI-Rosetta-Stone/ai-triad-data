# t/1858 (t/1775 follow-up): entity_mentions.json rebuild after entity batches 1-7

Run: `Update-EntityMentionIndex` (default paths, status approved), twice, on data main 072e7fc4 (batch 7, #168). The committed output is built on that tree; main has since moved to 4dbb5074 (#169, #170, source_index), which changes none of the build's inputs (below).

## Pins

- **Output:** `taxonomy/Origin/entity_mentions.json`. The Windows run wrote it with CRLF line endings, sha256 `ab4752acefff24e00324fe0bd1d8cb52f6f01e37175f995f468acd7b2364205f` (2,625,606 bytes, 83,674 CRLF); git stores it as LF (`*.json text eol=lf`), so the COMMITTED blob is that file with CRLF turned into LF, sha256 `7a3aa440f8a12f307e44b7894b3a3dc8658d94ab67f7b72c0e42e93b04cb9aa7` (2,541,932 bytes, no CR). Verified: replacing CRLF by LF in the run output gives exactly the committed blob. The freeze record binds the committed LF hash; the freeze record's own hash is a different value, in the record.
- **Builder (ai-triad-research origin/main 5b1badcc):** `Update-EntityMentionIndex.ps1` blob b6f7f6a504218cc21684492ff8ec30c9ada4d2ac, `EntityMentionIndexSteps.ps1` blob 7c9d75fe40041d8f78af7b24f796dbaf0502d3e5.
- **Inputs, identical at 072e7fc4 and 4dbb5074:** `entities.json` blob 57c2108282219aa40ef336eb1bc264c00c272335 (1,040 approved, 1,857 aliases), `source_evidence_index.json` blob e921438684b881a255edd3ae8250112c83faca6d, `summaries/` tree 8d29dfddf8b32d7cf012505ad129923764eda360. The sources directory (duplicate_of resolution) is not tracked as one tree here; it did not change between the two commits.
- **Not rescanned:** the 43 `node:*` containers are preserved verbatim by the cmdlet. New or changed node containers (4dbb5074 changes taxonomy node files) are not rescanned by this rebuild.

## Two byte-identical runs

| | what | output sha256 |
|---|---|---|
| run 1 | full build over the committed file, 3 h 22 min | ab4752ac...205f |
| run 2 | the cmdlet over run 1's output, 107 min: "unchanged, no write" | ab4752ac...205f |

Run 2 is a no-op because the cmdlet rewrites neither `extracted_at` nor the file when no container changed, so identical bytes after run 2 show the build is stable. Two independent full builds on the earlier base b39e44c9 (3 h 29 min each, now obsolete) differed only in the `last_modified` and `extracted_at` stamps (cd882412... and ba2b0a3c...); every other byte was equal.

## Counts (committed-file basis, as the TL measured the before)

| | before (072e7fc4) | after |
|---|---|---|
| containers | 2,977 | 4,586 (4,543 built + 43 `node:*` kept verbatim) |
| mentions | 5,074 | 9,358 |
| entities with a mention | 399 | 1,021 |
| indexed_status | approved | approved |

- 622 entities have a mention that had none; none of the 399 lost all.
- 20 entities have fewer mentions. The large ones are generic model entities that lose to the specific ones approved in batches 1-7 through longest-match: Claude (ent-034) 297 -> 132 (122 of the lost went to Claude Mythos 5, Opus 4.7, Sonnet-4, Opus-4.6 and similar), Gemini (ent-258) 158 -> 48 (106 to Gemini 3 Flash, Gemini 3, Gemini 3 Pro), GPT-5 (ent-081) 108 -> 26 (72 to GPT-5.2, 5.5, 5.6 Sol). The other lost mentions of those three, and the smaller drops, were not traced one by one.
- Byte checks: only `entity_mentions.json` differs from main; no CRLF.
