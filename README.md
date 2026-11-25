# 新释剑之街的异邦人 黑之神殿 · Simplified Chinese Localization

Localization workspace for *Stranger of Sword City Revisited* (新釈・剣の街の異邦人 ～黒の宮殿～), Nintendo Switch v1.0.1, title ID `0100A4B0197FE000`. The initial extraction contains 25,107 Japanese text records with empty Chinese fields.

| Working TSV in `tsv/by_module/` | Scope | Records |
| --- | --- | ---: |
| `01_eventtext_jp.tsv` | Event dialogue and messages | 18,429 |
| `02_tablepack_jp.tsv` | Quests, items, enemies, classes, skills, and related tables | 4,661 |
| `03_tutorial_jp.tsv` | Tutorial pages | 656 |
| `04_main_exe_ui_jp.tsv` | Executable UI and system strings | 1,328 |
| `05_readme_jp.tsv` | PICTUREGATE instructions | 33 |

Edit the `zh` column in the module TSVs. Each row uses `stable_id` as its identity and carries the source location, encoding, byte budget, and control tokens. Preserve the original rows and metadata. Text fields use escaped backslashes, tabs, carriage returns, and newlines. For example, type literal `\n` to preserve a source line break, and `\\` for a literal backslash. Tutorial and PICTUREGATE records may include English reference text.

The full TSV and JSON under `tsv/` retain the original extraction. The JSON stores control tokens as arrays and includes per-record source hashes. The TSV can contain quoted multiline fields in the `controls` column, so count records with a TSV parser. The extraction summary records the source version and source asset hashes.

Run the alignment and translation checks with Python 3.

```sh
python3 scripts/verify_alignment.py
```

The check reports translation coverage and catches edits to baseline fields, invalid escaping, and changes to extracted control tokens. It reports source-encoding and positive byte-budget warnings separately. CP932 lacks many Simplified Chinese characters, so a packaging workflow will need to resolve encoding and font coverage before those entries can ship.

See the [project plan](sosc_localization_project_plan.md) for batches and the [modification index](sosc_modification_index.md) for reviewed work. Project conventions are based on the [Grisaia localization repository](https://github.com/OthinusG/grisaia_zh_localization).
