# t/3635 and t/3077: rebuild entity_mentions.json

Authorization: TL go t/3077#2 (batch with the next change that needs a rebuild; D-256 (a)). The change: ai-triad-data#231 (t/3635).

One run of `Update-EntityMentionIndex` (code 994a059ec; alias matching, no AI call) on data 913581b4.

## Before and after
| | before | after |
|---|---|---|
| containers | 5716 | 5748 |
| all mentions | 12644 | 12732 |
| ent-097 Capital | 18 | 2 |
| ent-250 Nature | 31 | 23 |
| ent-200 Digital Services Act | 59 | 49 |
| ent-640 Colosseum | 10 | 14 |

- 118 containers differ: 51 `sei:`, 67 `summary:`. No `node:` container changed; no changed container held a human-made mention.
- Changes in containers whose text is unchanged: only the t/3064 matcher rules (`Capital`, `Nature`, `DSA` inside `ML-DSA` dropped; `COLOSSEUM` matched).
- A second run reports unchanged and leaves the bytes identical.

Not covered: entity-extraction proposals and the BDI evidence-boost weights (t/3635).
