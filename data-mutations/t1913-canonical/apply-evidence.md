# t/1913 canonical number fix: apply evidence

Main CI red after #172 (research tests/Write-PovTaxonomyFile.Tests.ps1, byte round trip of safetyist.json): reconcile_grounding.py wrote integral link_confidence as `1.0`; the canonical writer (JSON.stringify(o, null, 2) + newline via scripts/json-canonical.mjs) writes `1`. This PR re-serialises safetyist.json and skeptic.json through that canonical serializer and changes nothing else.

- taxonomy/Origin/safetyist.json: JSON deep-equal to #172: True; lines changed 6 of 129628; every changed line is `"link_confidence": 1.0` to `1`: True
- taxonomy/Origin/skeptic.json: JSON deep-equal to #172: True; lines changed 2 of 120764; every changed line is `"link_confidence": 1.0` to `1`: True

Byte round trip through Read-PovTaxonomyFile + Write-PovTaxonomyFile: accelerationist, safetyist, skeptic all byte-identical to the files in this PR (scratch check, CL).
