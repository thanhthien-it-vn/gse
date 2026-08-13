# AGENTS — Huong dan cho Cursor Cloud / Agent

Du an: dich **Graystone Saga (魔界之泉 / GSE)** sang **tieng Viet khong dau** (ASCII).

Repo: https://github.com/thanhthien-it-vn/gse

## Muc tieu

1. Dich het text trong `translations/extracted/*.json`
2. Dung **viet tat** khi `len(abbrev) > ascii_max` — xem `docs/HUONG-DAN-VIET-TAT.md`
3. Khong commit file game goc (.EXE, .IMG, .TBL patch chua test)

## Lenh / prompt mau (Cloud Agent)

Copy-paste khi tao Cloud Agent moi:

```
Doc AGENTS.md, ROADMAP.md, docs/HUONG-DAN-VIET-TAT.md.

Nhiem vu: dich file translations/extracted/<TEN_FILE>.json
- Dien translated (day du) va abbrev (vao game)
- abbrev phai <= ascii_max ky tu
- Chi dung a-z, A-Z, 0-9, space (KHONG dau tieng Viet)
- Dat status: "done" khi xong
- Commit + push len main

Uu tien: menu.json -> skill.json -> class.json -> item.json
Sau do: trich xuat TALK.TBL bang tools/extract_tbl.py --files TALK.TBL RUMOR.TBL
```

## Quy trinh moi session

1. `git pull`
2. Chon 1 file JSON phase chua xong (uu tien pending nhieu nhat)
3. Dich 50-100 dong / session
4. `git commit -m "dich <file>: batch N"` + `git push`
5. Ghi tien do vao ROADMAP.md neu can

## Quy tac dich

| Rule | Chi tiet |
|------|----------|
| Encoding | abbrev = ASCII only |
| Do dai | `len(abbrev) <= ascii_max` |
| Ten rieng | Giu am quen thuoc: Gaya, Kozin, Onis... |
| Phep thuat | Dung bang trong HUONG-DAN-VIET-TAT (Lua, Bang, Gio...) |
| Trung lap | Cung nghia = cung abbrev xuyen file |

## Pha con lai (ROADMAP)

- [x] Phase 0 partial: extract_tbl.py
- [ ] Phase 1: menu, skill, class, item (655 chuoi)
- [ ] Phase 2: trich + dich NPC, SCEENTRY...
- [ ] Phase 3: TALK.TBL, RUMOR.TBL (~2500 chuoi)
- [ ] Phase 0: build_patch.py + font Latin

## KHONG lam

- Khong dau tieng Viet (á, ệ, ...)
- Khong push file binary game
- Khong doi offset/id trong JSON
- Khong dich khi chua doc HUONG-DAN-VIET-TAT

## Tool

```bash
python tools/extract_tbl.py "D:/Game/GSE/Installed/TBL" -o translations/extracted
python tools/extract_tbl.py --files TALK.TBL RUMOR.TBL NPC.TBL
```

Game cai dat (local, khong commit): `D:\Game\GSE\Installed`
