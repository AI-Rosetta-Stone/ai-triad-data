# t/2280 (PI D-182 (a)): the PI's 2 new nodes completed and added, second PR

Nodes: `acc-intentions-145` (accelerationist) and `saf-intentions-269` (safetyist), as in the PI's local commit `a73b07a3` of 2026-12-12, which the first PR (#191, c935dc3c8) left out because the data repo's node-completeness check requires a plain description, synthetic phrases and index rows.

- Mechanical re-add (DevOps Lead, readd-new-nodes-t2280.mjs): the 2 nodes at their original positions, the 4 edges (edges.json byte-identical to the PI's blob), the 2 vectors in embeddings.json (4,424 entries, the 4,422 existing unchanged).
- AI step (ServerStorage with the D-163 key, run-complete-t2280.ps1): `Invoke-VernacularBatch` for both nodes (gemini-3.5-flash-lite, flash-lite:v2) and `New-SyntheticCorpus -PilotNodes` (38 calls, 86 statements, USD 0.0296 measured, cap USD 0.04; total about USD 0.03 against the PI's cap of under 0.05). AI-drafted, agent-labelled, never human-validated.
- Local step (Comp-Linguist): `Export-SyntheticEmbeddings -Format numpy`; its re-encode moved every old row by at most 1.3e-7 (float noise, a different sentence-transformers than the one that built main's files), so the old rows are kept as main's exact bytes and only the 43 new rows per node are taken from the export (splice-npy-t2280.mjs); `Test-TaxonomyNodeCompleteness -Strict` passes.
- Reads: Comp-Linguist read the 2 plain descriptions and the phrases (t/2280): acc-intentions-145's plain text has one embellishment; saf-intentions-269's is faithful; some real_world_example rows invent specifics (agent read).
