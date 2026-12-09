# t/1698 list 2: 61 new entities (ent-468..ent-528)

- Source of the names: capitalised report, law and institution names in the 342 debate transcripts and source texts, minus registry names and aliases and glossary terms; 204 appeared in 2+ debates, 63 had an exact English Wikipedia page that passed type and HTTP checks; Comp-Linguist kept 60 of the 63 (dropped: EU AI Act duplicate of ent-108, Tort Law, generic Department of Transportation). Debates are never named here (the data repo is public).
- ent-528 '2026 Unit 42 Global Incident Response Report' has no Wikipedia page; its link is the publisher's page, label 'Publisher', fetched with HTTP 200 and title '2026 Unit 42 Global Incident Response Report - Palo Alto Networks'.
- Descriptions: one sentence each in our own words (not Wikipedia text), trimmed to what the page lead supports; provenance `ai-drafted`; status `approved`; no `person` entities.
- Checks on the committed blobs vs origin/main: 61 new ids, contiguous ent-468..ent-528, 0 existing entities changed, entity order kept, entity_count 528; 61 new vectors (name and description, 384 floats each), 440 old vectors byte-equal; no name or alias collides with an existing one or within the batch; no CRLF; PowerShell writer round-trip byte-identical for entities.json and entity_embeddings.json.
- entity_embeddings.json is now about 11.6 MB; the POV-load size guard excludes it since #6459.
- Dependants now stale (8a-style): entity_mentions.json does not mention these 61 until rebuilt; the evidence index is unaffected.
