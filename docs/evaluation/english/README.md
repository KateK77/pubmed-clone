# MedResearch — English evaluation records

**500 cases · MedResearch 3.0 · 500 · en-2026-12-18-r1**

[Browse the English test explorer](https://healthcare-cua-observatory.onrender.com/projects/pubmed#tests)

This is the English reading edition of the selected historical evaluation, including its definitions, actual observations, failure and blocker reasons, acceptance findings, historical records, and evidence references. It does not report a new test run.

- [tests.json](tests.json): searchable English case summaries and acceptance definitions.
- [complete-records.jsonl.gz](complete-records.jsonl.gz): every detailed case, original field and historical record, with translated text. Decompress with Python's standard `gzip` module or a gzip-compatible archive utility.
- [manifest.json](manifest.json): case counts, recorded outcomes, source snapshot and file hashes.
- [Historical source archive](https://healthcare-cua-observatory.onrender.com/sources/pubmed): original source files and screenshot evidence.

Test IDs, ordering, outcomes, timestamps, history entries and evidence links are preserved. Original screenshots and source bytes are not rewritten. Frozen original-language artifacts remain available for provenance; use this English edition when reading or presenting the results. A source-record hash inside a translated record identifies the original bytes, not its English rendering. The manifest supplies the English file hashes separately.

Some tests intentionally use Chinese input. Those exact inputs are represented as literal Unicode escapes in English records so that the test stimulus is retained rather than substituted. Relative `/source/` evidence links resolve against `https://healthcare-cua-observatory.onrender.com`.

Source snapshot: `620aad472b595d4cb449`. Missing evidence and limitations are retained, not replaced or reclassified. The original suite identity is unchanged.
