# t/3966: one line per viewpoint in topic.json

- Change: three inserted lines; parsed file is equal to the old one apart from the three `wants` values. Not merged.
- topic.json sha256: 0c642b2a0541d3abf77c7f6a4709fa40853055c5007fe53a18e2a8c982fa4135 before, 597f2b398697c617e9eef4c96be1eaf723d5ecdbe19d9638902f397b2141e145 after.
- Live website code (d84fb3decad29103f7260141df869446a1a5173f): server parser accepts the file (its schema is loose, so a made-up field passes too); the public form does not carry `wants`, and the page parser ignores it with a warning if sent.
- PowerShell topic reader (origin/main 790ca25e5): loads, all three lines read.
- Debate command and Summary Viewer: use the same lib/topic parser.
