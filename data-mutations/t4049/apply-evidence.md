# t/4049: seven corrections (D-393)

- Go: t/4038#6 (PI, D-393). Texts: t/4049#1, used word for word. Merge terms: t/4049#3.
- Four first sentences, two `steelman_vulnerability` texts, `acc-beliefs-098` superseded by `skp-beliefs-268`.
- Edges naming the retired idea: 3 re-pointed. 4 stay on the retired id, as in t/4278: moving them would make 2 self-links and 2 duplicates, and deleting them would lose their rationale.
- Situations: 5 `linked_nodes` re-pointed or removed; the retired idea's `situation_refs` moved to the survivor. The old similarity provenance of those links is dropped (it was scored for the retired idea) and kept in the record.
- Cruxes: 2 re-pointed.
- `Write-PovTaxonomyFile.Tests.ps1` on this tree: 25 passed. `Test-TaxonomyIntegrity`: same 6 issues before and after.
- Not updated here: embeddings for the reworded ideas, and derived files (similarity cache, grounding and source indexes).
