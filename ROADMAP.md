# Roadmap dich GSE -> Tieng Viet (khong dau)

## Phase 0 - Co so (chua xong)

- [ ] Font Latin: sua/thay `PAT\MSW.PAT` hoac tuong duong de hien a-z
- [x] Tool trich xuat text (`tools/extract_tbl.py`)
- [ ] Tool build patch nguoc vao .TBL (`tools/build_patch.py`)
- [ ] Script test nhanh trong DOSBox

## Phase 1 - UI co ban (~700 chuoi)

- [ ] MENU.TBL - ten phep, menu
- [ ] ITEM.TBL - ten vat pham
- [ ] SKILL.TBL - ten ky nang
- [ ] CLASS.TBL - ten class
- [ ] Hoan tat `docs/HUONG-DAN-VIET-TAT.md` cho phase 1

## Phase 2 - Gameplay (~500 chuoi)

- [ ] NPC.TBL - ten NPC
- [ ] SCEENTRY.TBL - mo ta man
- [ ] SHOPLIST.TBL, SPECIAL.TBL

## Phase 3 - Hoi thoai (lon nhat)

- [ ] TALK.TBL (~1100 chuoi) - theo tung storyline
- [ ] RUMOR.TBL
- [ ] STORY00-07.TBL

## Phase 4 - Nen / nen

- [ ] ITEMDOC.TBZ (mo ta vat pham)
- [ ] File nen .PAZ neu co text

## Quy trinh GitHub (de dong gop)

1. Fork / clone repo
2. Chon file JSON trong `translations/extracted/`
3. Dien `translated` + `abbrev`, dat `status: done`
4. PR -> review -> merge
5. Milestone tag: `v0.1-menu`, `v0.2-items`, ...

## Uoc luong thoi gian

| Phase | Chuoi | Ghi chu |
|-------|-------|---------|
| 0 | - | 1-2 tuan (font + tool) |
| 1 | ~700 | 1-2 tuan dich + test |
| 2 | ~500 | 1 tuan |
| 3 | ~2500 | 1-2 thang (dich dan) |
| 4 | ? | tuy phat hien them |

**Ket luan: Kha thi neu lam dan + viet tat + GitHub.**
