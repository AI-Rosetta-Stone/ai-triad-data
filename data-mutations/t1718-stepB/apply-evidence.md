# t/1718 step B: entity proposals from the last 356 nodes

Frozen record: `frozen_entity_proposals_stepB.json` (N = 356 nodes and the node list, 489 targets: 488 new entities and the extraction log). Authorization: TL rulings t/1718#9 and #14 (the record's `go` cites #14; the hash-bound go is the merge authorization). Reviews: CL step B 30-mint check t/1718#21 (precision 28 of 30, duplicates 0 of 30, approve with notes) and its three drops.

## What was run

- Producer: `Invoke-EntityExtraction` (model claude-sonnet-4-6 via the enrichment.entity-extraction usage) on a plain (non-git) copy of taxonomy/Origin of ai-triad-data e562801a (step A merged), over the 356 fact-bearing nodes that still had no row in entity_extraction_log.json (476 less the 20 pilot and 100 step A nodes; list in the record). Research runner: PR #6506 at head 2a75b88965d28fa3309856dfd0d828967508e09c (since merged), with the three rules active in the run itself: the name (or an alias) must occur in the quote, single-token person names are rejected, and the resolver's exact match ignores punctuation and case.
- 18 batches of 20 (the last 16), 0 failed nodes, no stop rule hit. Measured cost $2.8121 ($0.0079 a node), CL's ledger entry on t/1050, TL go t/1718#14. Per batch: 0.1646, 0.1892, 0.1867, 0.2285, 0.1674, 0.1449, 0.1291, 0.1918, 0.1343, 0.1232, 0.1365, 0.1051, 0.1549, 0.1540, 0.1616, 0.1437, 0.1457, 0.1509.
- Yield: 491 minted, 463 linked to existing entities, 115 proposals rejected by the rules (75 name not in quote, 37 single-token person, 3 other).

## Dropped after CL's check ("dropped: CL step B check")

- ent-1256 Y. Li and ent-1127 M. S. Patel: initial-first person names.
- ent-1149 University of Wisconsin-Madison IRB Protocol 2019-1460: a protocol number typed as an institution.
- Result: 491 - 3 = 488 new proposed entities, ids ent-812 .. ent-1302 with three gaps; entities.json 781 -> 1269.
- Not changed: whether the validator gets an initial-first-person rule is the TL's decision (CL's note); nothing else was dropped or edited.

## Verification

- Structural (against origin/main e562801a): 0 entities removed, 0 existing entities changed, 488 added, all status proposed; envelope changes only entity_count (781 -> 1269) and last_modified. Log: 356 rows added (550 -> 906), 0 old rows changed.
- Committed blobs: entities.json sha256 67574cef3bd46b2e07a835c0de047a0820f110b3b48e94a19f8fdfcc60b82f07; entity_extraction_log.json sha256 b42c27fbbd792436d4284873ecc50405ba709b23ab3c20961a66682a47bbca3f (also in the record as output_blob_sha256). Both come from the module serializers, and a canonical round trip of each blob is recorded in the PR.
- Inputs are hashed in the record (scratch entities.json, scratch log, stepB-apply.ps1, the drop list, the node list). Model calls are not repeatable, so a repeat run would not give these bytes; the post-processing is deterministic.
- Not done here: entity_mentions.json is not rebuilt (proposals are not approved, so they do not enter public links).
