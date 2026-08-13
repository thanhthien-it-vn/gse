# Huong dan viet tat - GSE (Graystone Saga) tieng Viet khong dau

Muc tieu: text trong game ngan hon ban dich day du, tranh tran o man hinh DOS.

## Quy tac chung

1. **Khong dau** - chi dung a-z, A-Z, 0-9, space
2. **Uu tien viet tat da thong nhat** - xem bang duoi
3. **Do dai** - cot `ascii_max` trong file JSON = so ky tu toi da nen dung
4. **Neu van dai** - cat tu, bo danh tu, chi giu y chinh
5. **Ten rieng** - giu am Han-Viet rut hoac viet tat 2-3 chu (vd: `Gaya` -> `Gaya`, `Kozin` -> `Kozin`)

## Bang viet tat co dinh (dung lai xuyen suot)

### He thong / menu

| Goc (y nghia) | Viet day du | Viet tat game |
|---------------|-------------|---------------|
| 修行的鍛鍊 | Luyen cong | Luyen |
| 行商的命令 | Lenh thuong nhan | Thuong |
| 魔法的研究 | Nghien cuu phep | NC Phep |
| 魔法武器製成 | Che vu khi phep | Che VK |
| 階級的變更 | Doi cap bac | Doi cap |
| 魔法製成 | Che tao phep | Che phep |
| 完成託付 | Hoan thanh uy thac | Uy thac |
| 出發 | Xuat phat | Di |

### Vat pham / hoi phuc

| Goc | Viet tat |
|-----|----------|
| 藥草 | Thuoc co |
| 傷藥 | Thuoc th |
| 聖藥 | Thuoc than |
| 復靈丹 | Hoi mana |
| 癒合露 | Hoi mau |
| 神賜之葉 | La than |
| 不死甘露 | Cam chat |
| 解毒 | Giai doc |
| 眼藥 | Thuoc mat |

### Vu khi / trang bi

| Goc | Viet tat |
|-----|----------|
| 短劍 | Kiem ngan |
| 長劍 | Kiem dai |
| 金紋之弓 | Cung van |
| 巨靈之劍 | Kiem cu |
| 守護之靴 | Giay tho |
| 魔法長袍 | Ao phep |

### Phep thuat (8 he)

| He | Viet tat |
|----|----------|
| 火燄 / 火 | Lua |
| 凍結 / 冰 | Bang |
| 大氣 / 風 | Gio |
| 召喚 | Trieu |
| 神聖 | Than |
| 暗黑 | Toi |
| 幻術 | Ao |
| 回復 | Hoi |

### Ky nang chien dau

| Goc | Viet tat |
|-----|----------|
| 二段斬 | 2 doan |
| 地裂斬 | Cat dat |
| 水裂斬 | Cat nuoc |
| 牙龍亂舞斬 | Ran loan |
| 爆裂斬 | No |

### Trang thai / thuoc tinh

| Goc | Viet tat |
|-----|----------|
| 正義感 | Cong ly |
| 精神 | Tinh than |
| 體力 | Mau |
| 法力 | Mana |
| 等級 | Cap |
| 經驗值 | EXP |

## Vi du xu ly tran chu

| Goc | ascii_max | Ban dich | Viet tat trong game |
|-----|-----------|----------|---------------------|
| 極殺火燄壁 | 6 | Tu sat lua | C Lua |
| 迴轉火球術 | 8 | Cau lua quay | C.L quay |
| 好像很慌張似地，向著荒地的洞窟去了。 | (talk) | ... | (phase 3 - tach cau ngan) |

## Ghi chu cho nguoi dich

- File `translations/extracted/*.json`: dien cot `translated` (day du) va `abbrev` (vao game)
- Neu `abbrev` trong -> tool build dung `translated` (cat neu can)
- Danh dau `"status": "done"` khi da review
- **Khong** doi ten file .TBL khi chua test patch trong DOSBox
