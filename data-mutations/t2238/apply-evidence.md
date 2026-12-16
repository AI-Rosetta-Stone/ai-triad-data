# t/2238 incident, work ticket t/2246 (PI decisions D-173, D-174, D-175, D-178, D-182): the PI's 12-12 hand edits put back

Source: the PI's local commit `a73b07a3` ("Sync taxonomy and debate index updates", 2026-12-12), compared with its own parent `dfb136d0`. Onto main `bff9836b`.

What this commit holds (frozen record: frozen_targets.json, 11 targets):
- 10 hand-edited nodes: accelerationist `acc-beliefs-135`, `acc-intentions-106`, `acc-intentions-128`; safetyist `saf-desires-012`, `saf-intentions-161`, `saf-beliefs-106`, `saf-beliefs-203`, `saf-beliefs-237`, `saf-beliefs-263`, `saf-beliefs-299`: every field the PI's commit changed, exactly as written, except `plain_description`.
- The 9 plain descriptions of the nodes whose text changed: regenerated from the new wording (gemini flash-lite, D-174); `saf-intentions-161` and `saf-beliefs-263` re-done as agent-corrected wordings (D-175, D-178; Quality's wording, the Tech Lead's two edits to 263).
- `embeddings.json`: the 9 re-embedded vectors spliced into main's file (the machine's sentence-transformers differs from the one that built main's file, so a full regeneration would move all vectors); node_count unchanged (4422).

NOT in this commit (D-182 (a)): the 2 new nodes `acc-intentions-145` and `saf-intentions-269`, their 4 edges and their 2 vectors. They need a plain description, synthetic phrases and index rows before the data repo's node-completeness check accepts them; they follow in a second PR.

Checks: the repo's freeze-record checker passes; the committed `accelerationist.json` and `safetyist.json` round-trip through the canonical writer (JSON.stringify, 2 spaces, LF); the 4413 untouched embeddings entries are byte-identical to main's. Scripts: reapply-a73b07a3.ts and cut-new-nodes-t2246.mjs (code repo, operations/devops/drift-snapshots, DevOps Lead).
