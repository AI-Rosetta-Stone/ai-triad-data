# t/1718 step A: entity proposals from 120 nodes (pilot 20 + stratified 100)

Frozen record: `frozen_entity_proposals_stepA.json` (N = 120 nodes, the node list, 257 targets: 253 new entities, 3 existing entities with a new alias, and the extraction log). Authorization: TL rulings t/1718#9 and t/1718#14 (the record's `go` cites #14, the ruling that names the rules; the hash-bound go is the merge authorization). Reviews: CL pilot review t/1718#7, CL step A check t/1718#13.

## What was run

- Producer: `Invoke-EntityExtraction` (model claude-sonnet-4-6 via the enrichment.entity-extraction usage), on a plain (non-git) copy of taxonomy/Origin of ai-triad-data 563745f3, Pilot nodes ran on research main 905d64530 (no validator yet); step A nodes ran on PR #6506 at commit 813211574 (name-in-quote validator active). The single-token person rule and the punctuation-insensitive match of the PR head b14778b2b were applied afterwards by the post-processing below. Nothing else wrote to the data repo.
- Pilot: 20 nodes, the first 20 unlogged in index order (acc-beliefs-026 .. acc-beliefs-081), measured $0.2243 (plus at most about $0.07 of an earlier 5-call attempt that was not logged).
- Step A: 100 nodes stratified by prefix-category, seed 1718 (mulberry32, Fisher-Yates per group), allocation max(3, round(100 * n / 456)) adjusted to 100, from the 456 unlogged fact-bearing nodes that are not in the pilot. Allocation: acc-beliefs 4, acc-desires 3, acc-intentions 5, saf-beliefs 18, saf-desires 3, saf-intentions 13, skp-beliefs 21, skp-desires 3, skp-intentions 5, sit-* 25. Measured $0.9271 in 5 batches (0.1973 / 0.2820 / 0.1895 / 0.1521 / 0.1062), 0 failed nodes.
- Raw yield: pilot 67 minted, step A 216 minted (283 in all); step A also had 117 proposals linked to existing entities and 27 rejected by the validator.

## Rules applied after the run (TL t/1718#9, #14)

- Drop 3 pilot mints whose name is not in their quote (constructed labels): ent-540, ent-550, ent-563.
- Drop the 4 pilot mints CL judged wrong that the rule cannot see (TL p/37#998: known-wrong rows do not land): ent-538, ent-556, ent-584, ent-588.
- Drop the 16 single-token person mints of step A (bare surnames, CL's list in t/1718#13): ent-598 Favaro; ent-599 Clark; ent-630 Nguyen; ent-631 Nadi; ent-632 Pearce; ent-672 Dafoe; ent-673 Maas; ent-674 Barnett; ent-675 Scher; ent-676 Casper; ent-677 Krueger; ent-678 Hadfield-Menell; ent-709 Radanliev; ent-756 Bakiner; ent-779 Chhabria; ent-801 Myrzakhan.
- Fold 7 duplicates into their survivor, adding the removed entity's NAME as an alias only: ent-637 into ent-549 ('Kimi-K2'), ent-646 into ent-533 ('Claude Opus 4.6'), ent-648 into ent-548 ('DeepSeek V3.2'), ent-778 into ent-574 ('Kadrey v. Meta Platforms, Inc.') (these four survivors are pilot mints), ent-682 into the existing ent-335 ('Thaler v. Vidal'), ent-545 into the existing ent-305 ('Claude Opus 4.5'), ent-660 into the existing ent-204 ('Claude Opus 4'). Other aliases of the removed entities are not carried over (for example a bare 'Opus').
- Result: 283 minted - 3 - 4 - 16 - 7 = 253 new proposed entities; entities.json 528 -> 781; three existing records (ent-204, ent-305, ent-335) change only their aliases; the log gets 120 rows (430 -> 550) and the 430 old rows are byte-identical.
- DELIBERATE KEEPS that fail the name-in-quote rule: ent-561 (U.S. Department of Defense AI Strategy 2018) and ent-572 (Andy Warhol Foundation for the Visual Arts Inc. v. Goldsmith). CL judged both precise (t/1718#7; long forms the quote only abbreviates) and the TL ruled they stay (p/37#998). Curation can still reject them.

## Verification

- Structural (against origin/main): 0 entities removed from the 528, 253 added (all status proposed, ids ent-529 .. ent-811 with gaps where entities were removed), exactly 3 changed (aliases only), envelope changes only entity_count (528 -> 781) and last_modified. Log: 120 rows added, 0 old rows changed (processed_at text restored where the scratch run had re-serialised it), node_count 550, schema 1.3.0.
- Committed blobs: entities.json sha256 c67f5f543156495ec969568c32deff7c184b6142e31e1d02c126c2e9d9d35100; entity_extraction_log.json sha256 60d1d339f90f544b263a45cf1e76387fce1a5ea3628ca507c4514c49126f9f51.
- Canonical bytes: both files are written with the module serializers (Write-EntityStoreAtomic for entities.json; the log writer's ConvertTo-Json -Depth 8, utf8NoBOM); the round trip of the committed blobs is recorded in the PR.
- Inputs are hashed in the record (scratch entities.json, scratch log, stepA-apply.ps1, the duplicate list). Model calls are not repeatable, so the "two identical runs" proof applies to the post-processing, which is deterministic.
- Not done here: entity_mentions.json is not rebuilt. The proposals are not approved, so they do not enter public links; the three alias additions on approved entities (ent-204, ent-305, ent-335) change what the alias scanner can match, so the next entity_mentions rebuild will pick them up.
