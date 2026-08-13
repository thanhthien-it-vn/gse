# GSE — Graystone Saga (魔界之泉) bản tiếng Việt không dấu

Repo GitHub: **GSE** — fan translation DOS → tiếng Việt không dấu (ASCII + viết tắt).

Game gốc: Pegasus Japan 1994, bản DOS Đài Loan (GSE).  
Cài đặt tham chiếu: `D:\Game\GSE\Installed`

## Mục tiêu

- Dịch dần toàn bộ text trong file `.TBL` (và sau này `.TBZ`)
- **Tiếng Việt không dấu** (ASCII) — phù hợp font DOS
- **Tràn chữ → viết tắt** theo [docs/HUONG-DAN-VIET-TAT.md](docs/HUONG-DAN-VIET-TAT.md)

## Cấu trúc repo

```
GSE-VN/
  README.md
  ROADMAP.md
  docs/HUONG-DAN-VIET-TAT.md   # Bảng viết tắt chuẩn
  tools/
    extract_tbl.py             # Trích xuất chuỗi gốc → JSON
    build_patch.py             # (TODO) Gộp bản dịch → patch .TBL
  translations/
    extracted/                 # JSON từ game gốc
    patches/                   # File .TBL đã dịch (khi build xong)
```

## Bắt đầu nhanh

```bat
cd D:\Game\GSE-VN
python tools\extract_tbl.py
```

Mở `translations/extracted/menu.json`, điền:

```json
{
  "original": "火球術",
  "translated": "Cau lua",
  "abbrev": "C.Lua",
  "status": "done"
}
```

## Đưa lên GitHub

```bat
cd D:\Game\GSE-VN
git init
git add README.md ROADMAP.md docs tools translations .gitignore
git commit -m "Initial GSE-VN translation scaffold"
```

Tạo repo trên GitHub (vd. `gse-vietnamese`), rồi:

```bat
git remote add origin https://github.com/<ten-github>/GSE.git
git branch -M main
git push -u origin main
```

Thay `<ten-github>` bằng username GitHub của bạn (vd. `ThanhThien`).

## Trạng thái

| Phase | Nội dung | Trạng thái |
|-------|----------|------------|
| 0 | Tool + font | 🟡 Đang làm |
| 1 | Menu, item, skill | ⚪ Chưa |
| 2 | NPC, màn chơi | ⚪ Chưa |
| 3 | Hội thoại | ⚪ Chưa |

## Lưu ý pháp lý

- Chỉ fan patch / bản dịch cộng đồng — **không** phân phối game gốc
- Người chơi cần sở hữu bản game hợp lệ

## Liên quan

- Hướng dẫn chơi: `D:\Game\Huong Dan\Huong dan GSE.txt`
- Walkthrough gốc: [chiuinan - 魔界之泉](http://chiuinan.github.io/game/game/intro/ch/c31/bgs.htm)
