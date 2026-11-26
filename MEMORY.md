# Project Memory

- GitHub repository: `OthinusG/sosc_revisited_zh_localization`. The project branch is `main`.
- Initialized on 2026-11-25 for Nintendo Switch v1.0.1. The extraction summary identifies base title ID `0100A4B0197FE000` and update ID `0100A4B0197FE800` (v65536).
- The project starts from 25,107 Japanese records with empty `zh` fields. Module TSVs are the translation source of truth. The full TSV and JSON preserve the initial extraction and provide a baseline for QA.
- TSV text uses literal escape sequences for backslash, tab, carriage return, and newline. The JSON preserves decoded text and source hashes, with control tokens represented as arrays. The exporter recorded original Windows paths in the extraction summary for provenance.
- Tablepack and tutorial use CP932 in the source. Event, executable UI, and PICTUREGATE text use UTF-8. Byte limits apply where `max_bytes` is positive, measured after decoding TSV escapes. A zero value means the extraction supplies no positive byte limit.
- Packaging and in-game validation are pending. The initial inputs are text exports. Reimport behavior, Simplified Chinese encoding, and font coverage still need verification on the target build.
- 2026-11-26: All 31 localization batches (25,107 records across all 5 modules) completed Simplified Chinese translation and passed `scripts/verify_alignment.py` with 0 errors. `04_main_exe_ui_jp` (1,328 records) fits within UTF-8 `max_bytes` with 0 overruns. `02_tablepack_jp` and `03_tutorial_jp` emit 4,305 CP932 encoding/byte-budget warnings due to Simplified Chinese characters absent from CP932, pending packaging/font remapping.
