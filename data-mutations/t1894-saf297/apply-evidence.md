# t/1894: saf-beliefs-297

Base data main f7b02865. Texts file sha256 `3191a2ac03044a3e99c9cd72b000d1ca12b5c2817640dca2ddc51c9e2d4e4f71`. Reader: CL (agent), single read, not human-validated.

The node was the audit's 7th strict defect; the PI changed its description in data #180 and the plain text was regenerated. Re-read against the CURRENT description:

- STRICT: "creates an unfair advantage in testing": the node says the concealment problem affirms an *asymmetry* in instrument testing (a negative result proves the instrument failed); "unfair advantage" invents a claim of unfairness.
- STRICT: "industries often settle on outside-designed decoy tests ... as their final proof": the node lists such tests as the *proposed* settling evidence, not an observed industry habit.
- minor: "completely" x2 (intensifiers the node lacks); "safety system records" for the recording system.

OLD: When a safety system records no incidents, that lack of data does not prove the system works. Dangerous failures can simply evade the recording system entirely. This hiding problem creates an unfair advantage in testing: if a testing tool gives a negative result, it only proves that the tool itself failed, rather than showing that the system is safe. 

This happens because dangerous behaviors can stay completely missing from incident databases. A concealed threat can match normal population averages, making it completely invisible to standard tracking statistics by design. Because of this tool-failure asymmetry, you cannot use a broken testing tool as proof of safety. Instead, industries often settle on outside-designed decoy tests that are copied across different firms to serve as their final proof.

NEW: The absence of recorded incidents says little about failure modes that could evade the recording system itself. Concealment-capable behavior can be missing from incident databases, and a concealer that matches the population mean is invisible to divergence statistics by construction. The same concealment problem makes instrument testing asymmetric: a negative result proves the instrument failed, not that the system is safe, so a tool failure cannot be read as evidence of safety. The settling evidence proposed is outside-designed decoy tests replicated across firms. This is not a claim that missing evidence proves danger.

Only `plain_description` and `plain_description_provenance` (`agent-corrected`, after `plain_description_version`) change; the version stays flash-lite:v1.
