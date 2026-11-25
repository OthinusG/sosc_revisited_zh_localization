# Sword City Revisited Localization Plan

## Scope and acceptance

The target is a reviewed Simplified Chinese translation for the Nintendo Switch v1.0.1 extraction. The source baseline contains 25,107 records across five modules. Complete each batch when every entry has a reviewed translation or a documented exception, the structural check passes, and the modification index records the work.

Review dialogue by event, tables by source file, and tutorials by page. Keep names and mechanics consistent across modules. Use positive byte budgets and source encodings to flag packaging constraints. Verify CP932 handling, fonts, and layout on the target build before calling a patch ready.

## Initialization

- [x] Set up the workspace and confirm alignment across the extraction files.
- [x] Verify detection of malformed translation edits on a temporary copy.

## Translation batches

Batch numbers use 1-based data row positions within each module TSV, excluding the header. Use the listed stable IDs to confirm boundaries.

### 01_eventtext_jp

- [ ] 01.01 | Rows 1–865 | 865 records | `event/B001_0002` → `event/B118_0446`
- [ ] 01.02 | Rows 866–1,858 | 993 records | `event/B119_0002` → `event/B123_0323`
- [ ] 01.03 | Rows 1,859–2,715 | 857 records | `event/B124_0001` → `event/B130_0140`
- [ ] 01.04 | Rows 2,716–3,709 | 994 records | `event/B131_0002` → `event/C052_0048`
- [ ] 01.05 | Rows 3,710–4,630 | 921 records | `event/C068_0001` → `event/E007_0384`
- [ ] 01.06 | Rows 4,631–5,603 | 973 records | `event/E008_0002` → `event/E021_0050`
- [ ] 01.07 | Rows 5,604–6,466 | 863 records | `event/E023_0002` → `event/E100_0133`
- [ ] 01.08 | Rows 6,467–7,424 | 958 records | `event/E101_0002` → `event/E114_0228`
- [ ] 01.09 | Rows 7,425–8,415 | 991 records | `event/E116_0002` → `event/E214_0007`
- [ ] 01.10 | Rows 8,416–9,338 | 923 records | `event/E217_0001` → `event/E332_0277`
- [ ] 01.11 | Rows 9,339–10,275 | 937 records | `event/E333_0001` → `event/E700_0064`
- [ ] 01.12 | Rows 10,276–11,275 | 1,000 records | `event/E705_0001` → `event/E771_0161`
- [ ] 01.13 | Rows 11,276–12,203 | 928 records | `event/E772_0001` → `event/M161_0004`
- [ ] 01.14 | Rows 12,204–13,035 | 832 records | `event/M200_0002` → `event/R999_0025`
- [ ] 01.15 | Rows 13,036–14,035 | 1,000 records | `event/S_ChiefRoom_0001` → `event/S_ChiefRoom_1495`
- [ ] 01.16 | Rows 14,036–14,240 | 205 records | `event/S_ChiefRoom_1496` → `event/S_Event_0099`
- [ ] 01.17 | Rows 14,241–15,167 | 927 records | `event/S_Frim_0002` → `event/S_Frim_1402`
- [ ] 01.18 | Rows 15,168–16,167 | 1,000 records | `event/S_Guild_0001` → `event/S_Guild_1471`
- [ ] 01.19 | Rows 16,168–16,761 | 594 records | `event/S_Guild_1472` → `event/S_Guild_2375`
- [ ] 01.20 | Rows 16,762–17,667 | 906 records | `event/S_Palace_0002` → `event/S_Palace_1366`
- [ ] 01.21 | Rows 17,668–18,429 | 762 records | `event/S_Settlement_0001` → `event/S_WorldMap_0389`

### 02_tablepack_jp

- [ ] 02.01 | Rows 1–370 | 370 records | `table/board.dat/0001/title` → `table/class.dat/0010/talent_6`
- [ ] 02.02 | Rows 371–1,366 | 996 records | `table/enemy.dat/0000/name` → `table/enemy.dat/0171/action_36`
- [ ] 02.03 | Rows 1,367–1,898 | 532 records | `table/enemy.dat/0172/name` → `table/floor.dat/0089/hazard_3`
- [ ] 02.04 | Rows 1,899–2,897 | 999 records | `table/item.dat/0000/name` → `table/item.dat/0332/desc`
- [ ] 02.05 | Rows 2,898–3,896 | 999 records | `table/item.dat/0333/name` → `table/item.dat/0665/desc`
- [ ] 02.06 | Rows 3,897–4,661 | 765 records | `table/item.dat/0666/name` → `table/preset.dat/0006/nickname`

### 03_tutorial_jp

- [ ] 03.01 | Rows 1–656 | 656 records | `tutorial/page_000/line_00` → `tutorial/page_076/line_09`

### 04_main_exe_ui_jp

- [ ] 04.01 | Rows 1–1,000 | 1,000 records | `main_exe/0x2923E5` → `main_exe/0x2C036A`
- [ ] 04.02 | Rows 1,001–1,328 | 328 records | `main_exe/0x2C037A` → `main_exe/0x2CEFC6`

### 05_readme_jp

- [ ] 05.01 | Rows 1–33 | 33 records | `readme/picturegate/line_001` → `readme/picturegate/line_039`
