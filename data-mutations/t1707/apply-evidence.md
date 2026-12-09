# t/1707: ai-triad-data #135 (entity descriptions, merges, alias/type fixes)

Fast path (PI priority change, TL p/151#15): freeze record, rebase on main, TL recount and hash-bound go, merge.
Comp-Linguist's 30-sample accuracy check runs AFTER the merge; descriptions carry `description_provenance: ai-drafted`.

- Rebased onto data main cb20cc31 (t/1682 2b). The diff against main is unchanged by the rebase: 3 files, entities.json, entity_embeddings.json, entity_mentions.json.
- Frozen record: `frozen_t1707_entity_descriptions.json`, sha256 `edbc16de1964606db18902ac50dca79d2330f0f7cf27c044460914264212dfb3` (335 targets: 332 entity ids + entity_embeddings.json + entity_mentions.json; hash by `freeze_record_check.py hash`).
- 331 described ids (all 440 approved entities now have a description, 0 without). 16 deprecated: 15 with `merged_into`, ent-345 deprecated with no merge target. 13 alias lists and 3 types changed (ent-188, ent-352 institution to artifact; ent-360 artifact to institution). No entity added or removed.
- 6a canonical bytes: all three files round-trip through the module's writer form (`ConvertFrom-Json | ConvertTo-Json -Depth 12`, `Write-EntityStoreAtomic`), PowerShell check on the rebased tree. entities.json and entity_mentions.json also round-trip through Python `indent=2`; entity_embeddings.json does not, on main as well as at head (producer float format), so no new format drift.
- entity_embeddings.json is 10,199,613 bytes (main: 6,750,395), 286,147 bytes under the 10 MiB (10,485,760) guard. Follow-up ticket needed before the next entity growth.
- embeddings-regen.yml triggers on `taxonomy/Origin/*.json`; `changed_embedding_ids.py` lists entity_extraction_log.json as ignored, so the effect on embeddings.json of this merge is for the recount to confirm.
- Dependants stale after merge (8a): source_evidence_index.json (t/1709, PowerShell), entity-extraction proposals, evidence-boost weights.
