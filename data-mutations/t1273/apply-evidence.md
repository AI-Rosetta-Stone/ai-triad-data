# t/1273 D-106 node PR: apply evidence

Built by Comp-Linguist on data main 072e7fc4 (scratch worktree). Agent-labelled, never human-validated; every node text is AI-drafted (the PI accepted the proposals, D-106).

## POV rule table (TL t/1273#19 rule 2; tie rule accepted by the TL)

Document camp = the POV with most key_points in the document summary (ties: undetermined). Cluster POV = the camp holding a strict majority of the cluster's documents; otherwise the camp with most claims, then order acc, saf, skp.

| cluster | node | kind | POV | documents | camp counts (docs) | undetermined docs | rule |
|---|---|---|---|---|---|---|---|
| c009 | saf-intentions-268 | intention | saf | 7 | {'saf': 5, 'skp': 1} | 1 | majority (5 of 7 documents) |
| c017 | saf-beliefs-302 | belief | saf | 9 | {'saf': 6, 'acc': 1} | 2 | majority (6 of 9 documents) |
| c018 | skp-beliefs-340 | belief | skp | 4 | {'skp': 2, 'saf': 1} | 1 | NO STRICT MAJORITY (top camp 2 of 4 documents) -> most claims {'skp': 8, 'saf': 1} |
| c025 | saf-beliefs-303 | belief | saf | 5 | {'saf': 4} | 1 | majority (4 of 5 documents) |
| c044 | sit-504 | situation | (sit) | | | | situations carry no POV |
| c058 | saf-beliefs-304 | belief | saf | 4 | {'saf': 3} | 1 | majority (3 of 4 documents) |
| c076 | sit-505 | situation | (sit) | | | | situations carry no POV |
| c084 | saf-beliefs-305 | belief | saf | 4 | {'saf': 3} | 1 | majority (3 of 4 documents) |
| c106 | saf-beliefs-306 | belief | saf | 4 | {'saf': 4} | 0 | majority (4 of 4 documents) |
| c119 | sit-506 | situation | (sit) | | | | situations carry no POV |
| c133 | sit-507 | situation | (sit) | | | | situations carry no POV |
| c152 | sit-508 | situation | (sit) | | | | situations carry no POV |
| c161 | saf-beliefs-307 | belief | saf | 4 | {'saf': 2} | 2 | NO STRICT MAJORITY (top camp 2 of 4 documents) -> most claims {'saf': 3} |
| c172 | sit-509 | situation | (sit) | | | | situations carry no POV |
| c200 | saf-beliefs-308 | belief | saf | 4 | {'skp': 1, 'saf': 3} | 0 | majority (3 of 4 documents) |
| c260 | saf-beliefs-309 | belief | saf | 4 | {'saf': 4} | 0 | majority (4 of 4 documents) |

## Merges (no node text changed; links in cluster-node-links.json)

c011, c180, c246 into saf-intentions-268 (c009); c126 into saf-beliefs-307 (c161); c012 and c001 into skp-beliefs-215; c055 into acc-beliefs-096; c122 into sit-048; c179 into sit-043; c249 into sit-171.

## Checks run on the built tree

- Test-TaxonomyNodeCompleteness -Strict: Pass, 0 new gaps (the 10 POV nodes have plain_description, synthetic phrases, index rows).
- Test-SituationBdiCompliance -ChangedOnly (base 072e7fc4): Pass, 415 of 415, 0 fail.
- embed_taxonomy.py update on the 16 ids: No change (vectors current); recipe reproduced 3 existing vectors at cosine 1.0 before use.
- Existing nodes unchanged: 0 of 1,049 existing POV/situation nodes differ; label and description of the 16 equal the sheet text byte for byte.
- Synthetic vectors: all existing nodes' rows equal at their new positions (saf 402 to 411 nodes, skp 408 to 409; 17,594 to 17,962 and 17,890 to 17,931 rows).

## Spend (t/1050 #223)

Synthetic corpus 0.1384 USD measured from provider usage (167,729 in, 35,232 out, 190 calls, 0 failed); vernacular (10 calls) and situation interpretations (6 calls) are not measured by their cmdlets, estimated under 0.03 USD together. Cap 0.50.
