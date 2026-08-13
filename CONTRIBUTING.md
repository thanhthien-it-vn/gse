# Huong dan dong gop (GitHub)

## Ai co the lam gi

- **Dich** - dien JSON, mo PR
- **Review** - kiem tra viet tat, do dai `abbrev` <= `ascii_max`
- **Test** - chay patch trong DOSBox, bao loi hien thi
- **Font** - phase 0, chu Latin trong game

## Quy trinh 1 chuoi

1. Mo `translations/extracted/<file>.json`
2. Tim dong `"status": "pending"`
3. Dien:
   - `translated` - ban day du (de doc)
   - `abbrev` - ban vao game (ngan)
4. Dat `"status": "done"`
5. PR voi mo ta: `dich ITEM.TBL: 10 dong`

## Rule review

- [ ] Khong dau tieng Viet
- [ ] `len(abbrev) <= ascii_max` (uu tien)
- [ ] Dung bang `docs/HUONG-DAN-VIET-TAT.md`
- [ ] Ten rieng dong bo xuyen file

## Nhanh phase 1

Uu tien file nho truoc:

1. `menu.json` (64)
2. `skill.json` (73)
3. `class.json` (114)
4. `item.json` (404)

## Khong commit

- Game goc (.EXE, .IMG, ...)
- File save nguoi choi
