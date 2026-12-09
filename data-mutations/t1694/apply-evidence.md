# t/1694 batch 1: Wikipedia links for 157 approved entities

- Source of URLs: English Wikipedia API `fullurl` of the page the entity name or an alias resolves to (no model, no composed URL). Accepted only when: non-disambiguation page, no section redirect, page title equals or contains the queried name, Wikidata instance-of fits the entity type, HTTP 200. Sheet and per-query evidence outside the repo (C:\tmp\c\ps2).
- Batch = 131 verified minus 2 downgraded by the short-alias re-check (ent-023 o1, ent-365 2014 Anti-Maduro protests; to Comp-Linguist) plus Comp-Linguist's 24 YES from the 34 review rows (t/1694#7) plus 4 family pages the TL ruled acceptable (t/1694#8), plus 2 GPT-4 variants (ent-119, ent-456) labelled as family because they share the GPT-4 page with ent-014.
- Not linked: the 6 alias collisions (ent-127, ent-223, ent-225, ent-325, ent-440, ent-461).
- Write: `Write-EntityStoreAtomic` over `entities.json`; per listed entity only `external_refs` (one entry appended) and `last_modified` change; envelope `last_modified` changes. ent-361 already had one ref; the Wikipedia ref is appended. No vectors or mentions touched.
- Checked on the working file before commit: exactly the 157 listed ids differ from main, each only in `external_refs` and `last_modified`, each `external_refs` equals the old list plus the one new entry.
