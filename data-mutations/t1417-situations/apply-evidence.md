# t/1417 step 3: plain descriptions for 5 situations nodes (t/1415)

- Go: t/1417#1 plus the TL's ruling p/37#734 (separate PR). gemini-3.5-flash-lite, 5 calls, estimated < $0.01 (usage is not recorded; defect t/1431).
- Frozen list: sit-488, sit-490, sit-491, sit-492, sit-493 (the only live situations nodes with no plain text; sit-154 is deprecated).
- Verified on the file: exactly those 5 nodes changed, only plain_description and plain_description_version differ, file-level keys unchanged, version flash-lite:v1, normalised difflib ratio plain vs formal 0.012 to 0.124 (limit 0.85).
- Canonical bytes: the key insert (t/1421) left non-canonical layout again; rewritten through scripts/json-canonical.mjs (content equal) and canonical(parse(file)) == file byte for byte.
