# t/2394: commit the PI's corpus re-summarise (gemini-3.5-flash-lite), amended (T2 data-mutation)

Anchor: t/2394. PI decision D-192 (a): keep the run. TL rulings t/2394#13 and #16. **No merge before the PI's go item** (a corpus write); the record's `go` is the TL's ruling comment t/2394#16. Quality's sample: t/2394#15. Comp-Linguist's view: t/2394#14.

## Origin of the files
The shared data checkout held an uncommitted `Invoke-BatchSummary` run (an interactive console of the PI's account, 12-16 08:52 to 19:45 EST). The original state is archived outside every repo (`C:/Users/jsnov/archive-t2394`: frozen list of 1,317 entries, sha256 `78095341e9199e74a3e67217747bf65dfd78980852f14c3761b9f102b1dd6be6`; a reverse-applying patch; a hash-verified zip of the untracked files).

## What this PR contains (base: data origin/main `870617c9`)
- 671 summaries (656 modified, 15 new), written by `build_pr.py` from the frozen list: canonical `json.dumps(indent=2, ensure_ascii=False)` plus LF, which all 697 files already round-tripped through.
- 604 `qbaf-conflicts/qbaf-analysis-2026-12-16-*.json`: the latest file per document set. 14 older duplicates are dropped.
- `.summarise-queue.json` (+15 documents appended) and `calibration/core/extraction-metrics.jsonl` (+15 lines), as the run left them.
- `data-mutations/t2394/`: this file and `frozen_resummarise.json` (1277 whole-file targets with `file_sha256`; record hash `e343c1335b4c653785b88f9298d0134eafc0b99022067de781702707a888b21d`).

## Excluded (stay at their committed version)
**25 degraded summaries** (22 whose key points went to 0 and 3 whose claims went to 0; Comp-Linguist's `degraded-25.txt`, which equals my own rule; TL ruling t/2394#16):
- `ai-contracting-practical-legal-guidance-growing-businesses-2026.json`
- `anthropic-pays-authors-15-billion-settle-copyright-2026-1.json`
- `applying-ostroms-principles-age-artificial-intelligence-2026.json`
- `artificial-intelligence-investment-management-regulatory-2026.json`
- `context-decay-orchestration-drift-rise-silent-failures-ai-2026.json`
- `documentation-paradox-ai-corporate-duty-record-2026.json`
- `dreyfus-revisited-third-wave-artificial-intelligence-2026.json`
- `energy-efficiency-requirements-under-eu-ai-act-2026.json`
- `federal-court-rules-clients-ai-generated-documents-not-2026.json`
- `generative-ai-end-user-license-agreements-what-users-need-2026.json`
- `googles-water-stewardship-commitments-local-communities-2026.json`
- `holding-ai-accountable-addressing-ai-related-harms-through-2026.json`
- `how-tell-ai-what-do-part-ii-2026.json`
- `logic-collective-action-analytical-report-theory-groups-2026.json`
- `name-right-regime-microsoft-shareholder-suit-limits-ai-2026-1.json`
- `next-music-asset-how-no-fakes-act-could-reshape-music-2026.json`
- `oecd-framework-classification-ai-systems-2026.json`
- `practical-tech-leader-2026-1.json`
- `regulatory-sandbox-ai-2026.json`
- `responsible-ai-overview-from-explainability-responsibility-2026-1.json`
- `skin-game-dear-business-why-ai-value-demands-shared-2026.json`
- `state-statutes-project-2026.json`
- `thaler-v-vidal-2026-1.json`
- `theory-economic-regulation-2026-1.json`
- `towards-coordinated-global-approach-ai-environmental-2026.json`

**1 held for a second PR** (links to the PI's two new nodes `acc-intentions-146` and `saf-intentions-270`, which exist only in uncommitted taxonomy edits): `fools-gold-defensive-deception-against-safety-removal-2026.json`.

Not touched, and not shown to be this run's: `taxonomy/Origin/*` (6 files) and `debates/.debate-index.json`.

## Dead links stripped (11; model-invented node ids, dropped the way sanitizeNodeIds drops unknowns, no fuzzy correction)
- `ai-now-2023-landscape-confronting-tech-power-2026.json`: `factual_claims[4].linked_taxonomy_nodes` = `sk-beliefs-047` removed
- `evaluating-ai-providers-frontier-safety-frameworks-2026.json`: `factual_claims[69].linked_taxonomy_nodes` = `4.1.1` removed
- `evaluating-ai-providers-frontier-safety-frameworks-2026.json`: `factual_claims[70].linked_taxonomy_nodes` = `1.1.1` removed
- `evaluating-ai-providers-frontier-safety-frameworks-2026.json`: `factual_claims[71].linked_taxonomy_nodes` = `3.2.4.2` removed
- `evaluating-ai-providers-frontier-safety-frameworks-2026.json`: `factual_claims[72].linked_taxonomy_nodes` = `4.5.3` removed
- `foundational-challenges-assuring-alignment-safety-large-2026.json`: `factual_claims[53].linked_taxonomy_nodes` = `saf-beliefs-080` removed
- `guidance-ai-children-30-2026.json`: `factual_claims[10].linked_taxonomy_nodes` = `skp-intentions-081` removed
- `law-following-ai-designing-ai-agents-obey-human-laws-2026.json`: `factual_claims[22].linked_taxonomy_nodes` = `saf-beliefs-047` removed
- `model-cards-model-reporting-2026.json`: `factual_claims[4].linked_taxonomy_nodes` = `sk-intentions-160` removed
- `regulatory-tide-goes-out-what-global-ai-governance-2026-3.json`: `factual_claims[0].linked_taxonomy_nodes` = `saf-beliefs-012` removed
- `regulatory-tide-goes-out-what-global-ai-governance-2026-3.json`: `factual_claims[3].linked_taxonomy_nodes` = `saf-beliefs-012` removed

After the strip, no included summary has a link that fails to resolve in this tree's taxonomy (checked). Seven documents are touched by it; a claim left with an empty `linked_taxonomy_nodes` list is simply unlinked.

## Recount of the included set (656 modified documents, HEAD to new)
factual_claims 4,012 to 6,213; key_points 9,544 to 8,511; unmapped_concepts 912 to 429; key points with a null node id 1,443 to 2,117; **opposed + strongly_opposed key points 347 to 97 (-72%)**, which t/2330's rebuttal block relies on (Comp-Linguist). Quality found claims sound and verbatims grounded, and the key-point side a regression on a large part of the corpus (t/2394#15).

## qbaf files dropped (an older run for the same document set)
- `qbaf-analysis-2026-12-16-085552.json`
- `qbaf-analysis-2026-12-16-090025.json`
- `qbaf-analysis-2026-12-16-090336.json`
- `qbaf-analysis-2026-12-16-090602.json`
- `qbaf-analysis-2026-12-16-090814.json`
- `qbaf-analysis-2026-12-16-091044.json`
- `qbaf-analysis-2026-12-16-091400.json`
- `qbaf-analysis-2026-12-16-091817.json`
- `qbaf-analysis-2026-12-16-092201.json`
- `qbaf-analysis-2026-12-16-092514.json`
- `qbaf-analysis-2026-12-16-092917.json`
- `qbaf-analysis-2026-12-16-093212.json`
- `qbaf-analysis-2026-12-16-093651.json`
- `qbaf-analysis-2026-12-16-093839.json`

## Rollback
Restore the files from data main before this commit (a rollback is its own T2 round), or from the archive above.
