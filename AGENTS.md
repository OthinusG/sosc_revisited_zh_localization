# Sword City Revisited Localization Guidelines

This workspace targets Simplified Chinese localization of 《新释剑之街的异邦人 黑之神殿》 for Nintendo Switch v1.0.1. Read [README.md](README.md), [MEMORY.md](MEMORY.md), and the [project plan](sosc_localization_project_plan.md) before editing.

- Edit only the `zh` field in `tsv/by_module/*.tsv`. Preserve the header, row order, `stable_id`, source metadata, Japanese text, English reference, UTF-8 BOM, and TSV escaping. Use a TSV parser for bulk operations.
- Treat the full TSV, JSON, and extraction summary under `tsv/` as immutable extraction baselines. Use `stable_id` for joins and review, and keep grouped records in context.
- Preserve control tokens, placeholders, and line breaks in their source order. Keep names, classes, skills, and mechanics consistent across dialogue and UI. Use `en_ref` as supplementary context where present.
- Use batches of at most 1,000 records. Run `python3 scripts/verify_alignment.py` after edits, record reviewed batches in the [modification index](sosc_modification_index.md), and check off completed tasks in the plan. Resolve encoding and byte-limit warnings before marking a batch ready for packaging.
- Store scratch files in `tmp/`. Use Python 3 and the standard library for project scripts.
