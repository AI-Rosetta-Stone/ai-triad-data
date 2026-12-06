# t/1417 step 1: plain descriptions for 67 nodes (t/1415)

- Go: t/1417#1 (the PI asked for the fix, t/1415#1). Model gemini-3.5-flash-lite only; cap $5 for both steps. Step 1 estimated well under $0.05 (67 calls, ~400 tokens in and ~150 out each; the cmdlet does not report tokens).
- Frozen list: 67 ids (acc 14, saf 25, skp 27) from the TL's 69; acc-beliefs-093 and saf-intentions-217 already had plain text at base ed7da2fe and are excluded. Not touched: sit-488, sit-490..493 (also lack plain text; out of scope unless the TL asks).
- Written in an isolated worktree of origin/main; the shared data tree (with other actors' WIP) was not touched.
- Verified on the files: exactly the 67 ids changed; only plain_description and plain_description_version differ; node order and file-level keys unchanged; 67/67 carry flash-lite:v1; max normalised difflib ratio plain vs formal 0.154 (limit 0.85).
- Canonical bytes (element 6a): Save-JsonNodeFieldEdits' key insert left non-canonical inline layout in all three files (the same shape as t/4836). The files were rewritten through scripts/json-canonical.mjs (content equal before and after), and canonical(parse(file)) == file byte for byte for all three.
