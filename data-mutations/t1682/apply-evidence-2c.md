# t/1682 part 2c: group C, the PI's edge-discovery output

Anchor: t/1682 (TL p/37#959 go for 2c). Built from the sha256-verified backup of the PI's tree (C:/tmp/c/t1682/backup, MANIFEST.json), never from the live tree, on top of main 6ef9c902 (after 2b and #135).

## Checks
- edges.json: byte-identical to the output of the registered edges-hybrid writer (Write-EdgesFile) given the file parsed with ConvertFrom-JsonPreserveShape (C:/tmp/c/t1682-edges-rt.ps1; `cmp` identical, 16,851,113 bytes). A plain ConvertFrom-Json round trip would drop trailing zeros on 71 timestamps: a read artifact, not a defect of the file.
- edges.json: 34,764 -> 34,889 edges (+125); the first 34,764 are unchanged; all 125 new edges have both endpoints in the taxonomy on main; 56 of them touch sit-498..503 (merged in #140).
- edge_discovery_log.json: 2,768 -> 2,785 entries (+17), last_modified 2026-12-06 -> 2026-12-08; no registry entry (unregistered file), so the check is additions-only vs main.
- policy_actions.json: policy_count 1,630 -> 1,631; one new policy, pol-3431 ('Mandate revenue-sharing or syndication licensing fees for AI-generated search summaries', source_povs skeptic); order of the others unchanged, none changed. No registry entry; additions only.
- All three files LF, one trailing newline.
- Embeddings: pol-3431 gets its embeddings.json entry from the data repo's embeddings-regen workflow after this merges; the PI's app-produced embeddings.json is not landed (2d dropped: main's CI re-encode already covers the 18 changed and 18 added nodes within 1e-6, t/1682#28).

## Landed files (sha256 of the committed blob)
- `taxonomy/Origin/edges.json` sha256 `8fdd106e047a1d35d453875d40faddbb22aecabdd30fafc016df73ec9344c1fe`
- `taxonomy/Origin/edge_discovery_log.json` sha256 `e575d9d67a6a420ca07c43cfe90f094a8ffa6bd3c72705818ba3b49bdd849729`
- `taxonomy/Origin/policy_actions.json` sha256 `73db45c6f92c62d534a5cffcab464589cf822dc03ed8affc14ef34458d5d007d`
