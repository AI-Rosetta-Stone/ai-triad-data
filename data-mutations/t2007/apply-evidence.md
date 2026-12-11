# t/2007: the PI's 12-10 desktop-app taxonomy edits

Source: uncommitted edits in the shared checkout (HEAD 913237d5), 12-10 19:27 to 20:59 EST, backup patch C:/tmp/c/data-checkout-uncommitted-20261211.patch. Applied by CL (agent, never human-validated) node by node onto data main fc5b1fb1 with the canonical writer (each file reproduced byte for byte before editing; edges.json in its own one-edge-per-line format).

## Nodes
Modified (origin had not changed any of them; the PI's version replaces the node whole): acc-intentions-078, acc-desires-039, acc-beliefs-083, acc-intentions-116, acc-beliefs-093, acc-intentions-124, acc-beliefs-114, acc-intentions-127, acc-intentions-128, saf-intentions-215, saf-intentions-217, saf-beliefs-239, saf-intentions-259, saf-desires-034, saf-intentions-262, saf-beliefs-297, skp-beliefs-129, skp-beliefs-315, skp-beliefs-325, skp-intentions-179.
New: acc-intentions-144; saf-beliefs-310 (the PI's 'Silence as Non-Evidence of Safety', created as saf-beliefs-302); skp-beliefs-341 (the PI's 'Correlation Testing of Shared Evaluation Instruments Before Statutory Pricing', created as skp-beliefs-340).

## Id collision
#169 (D-106) added different nodes under saf-beliefs-302 and skp-beliefs-340; they keep their ids. The PI's two nodes take the next free ids in their category (saf-beliefs max was 309, skp-beliefs max 340). References remapped: the node ids inside the two nodes, and the edges below. The debate files that cite the old ids are gitignored local files and are not part of this change.

## Entities
Added ent-1303 Bruce Yandle, ent-1304 Bootleggers-and-Baptists model, ent-1305 SB 1047, ent-1306 ASHP, ent-1307 Price-Anderson nuclear liability law, ent-1308 PREP Act. entity_count 1269 to 1275.

## Edges
9 new, appended at the end: 3 from saf-beliefs-310 (to saf-intentions-005 SUPPORTS, saf-beliefs-240 CONVERGES_WITH, saf-beliefs-233 TENSION_WITH), 4 from acc-intentions-144 (to acc-intentions-124 CONVERGES_WITH, acc-intentions-116 SUPPORTS, acc-beliefs-104 INTERPRETS, acc-intentions-128 TENSION_WITH), 2 from skp-beliefs-341 (to skp-intentions-179 SUPPORTS, skp-beliefs-318 SUPPORTS). No edge removed or changed.

## Embeddings
embed_taxonomy.py update --ids for the 23 changed or new nodes (all-MiniLM-L6-v2, local, $0); the local embeddings.json is not merged. node_count 4419 to 4422; line endings normalised to LF (the script writes CRLF on Windows).

## Not done here
concept_refs, entity_refs, used_by_nodes and grounding_index are NOT refreshed (propose-only grounding, t/1915): 17 nodes changed their description, so their stored grounding is stale, and the 3 new nodes have none. debates/.debate-index.json (a cache) is not landed.

## Delta 2: node-completeness fix (TL p/140#660)
The PI's desktop-app edits left 23 nodes without plain_description (the app clears it when a description changes) and the 3 new nodes without synthetic phrases and index rows. Fixed here:
- Invoke-VernacularBatch -Id <23 nodes>, gemini-3.5-flash-lite, the rule-10 prompt of #6764 (not yet on main; script identical between the tested head 1888f494 and 2f8c9a623), 23 calls, 0 failed, only plain_description fields changed. The version tag stays flash-lite:v1 (the batch default); these 23 texts therefore carry v1 but come from the tightened prompt.
- New-SyntheticCorpus -PilotNodes acc-intentions-144,saf-beliefs-310,skp-beliefs-341: 57 calls, 129 statements, measured 0.0468 USD of a 0.25 cap; Export-SyntheticEmbeddings -Format numpy: the three embeddings_*.npy and index_*.json are rewritten (existing rows equal up to 1.3e-7 float noise, the 3 nodes added); corpus_*.json and metadata.json updated. All written LF.
- Test-TaxonomyNodeCompleteness -Strict passes locally on this tree.
- CL read of the 23 new texts (one reader, agent-labelled, not scored against a bar): faithful in meaning; two borderline: saf-beliefs-297 ('industries often settle on outside-designed decoy tests' recasts a proposal as a habit) and saf-desires-034 ('some damage claims go unpaid' for the claims-blind dead zone).
