# t/1894 / t/1897: plain_description_provenance on the 11 step-1 hand-fixed nodes

Base: data main 9166961d (blobs in the record). Change: ONE field added per node, `plain_description_provenance: "agent-corrected"`, placed right after `plain_description_version`. `plain_description`, `plain_description_version` ("flash-lite:v1", unchanged on purpose, t/1894#4) and every other field are untouched.

Why: #6830 made flash-lite:v2 the default of Invoke-VernacularBatch, so the next run regenerates every unmarked v1 node. The 11 nodes below were hand-fixed in data #170 (apply-evidence of data-mutations/t1894/). #6744 (t/1897) makes the batch skip a node whose provenance is `human-edited` or `agent-corrected`.

Why `agent-corrected` and not `human-edited`: the new texts were written by an agent (Comp-Linguist) from the node description only and read by the TL (t/1894#4); no person wrote them, and t/3131 reserves `human-edited` for a person's text. The value is the more cautious one and is protected by the batch skip all the same.

Nodes (11): acc-beliefs-055, acc-beliefs-137, acc-desires-043, acc-desires-046 (accelerationist.json); saf-beliefs-060, saf-beliefs-304, saf-beliefs-309, saf-desires-009, saf-desires-032 (safetyist.json); skp-desires-069, skp-intentions-177 (skeptic.json).

Checks run: the writer (json.dumps indent 2, integral floats as ints, LF) reproduced all 3 node files byte for byte before the edit; diff = 13 insertions and 2 deletions in 3 files (the 2 deletions are the previous last key getting a trailing comma, on 2 nodes); 11 `plain_description_provenance` lines added, no other line. The record hash equals the hash of data #170's record (fa619010...) because the hash covers only the target list, which is the same 11 ids; this record is a new file in its own folder.
Not run here: Test-TaxonomyNodeCompleteness -Strict (CI runs it).
