#!/usr/bin/env python3
"""Trich xuat chuoi Big5/ASCII tu file .TBL cua GSE (Graystone Saga)."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

BIG5_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf\uf900-\ufaff]")


def extract_big5_runs(data: bytes) -> list[tuple[int, bytes, str]]:
    out: list[tuple[int, bytes, str]] = []
    i = 0
    while i < len(data) - 1:
        if 0xA1 <= data[i] <= 0xF9 and data[i + 1] >= 0x40:
            start = i
            buf = bytearray()
            while i + 1 < len(data) and 0xA1 <= data[i] <= 0xF9 and data[i + 1] >= 0x40:
                buf.extend(data[i : i + 2])
                i += 2
            try:
                text = bytes(buf).decode("big5").strip()
            except UnicodeDecodeError:
                continue
            if len(text) >= 2 and BIG5_RE.search(text):
                out.append((start, bytes(buf), text))
        else:
            i += 1
    return out


def ascii_budget_after(data: bytes, start: int, raw_len: int) -> int:
    """Uoc luong so byte ASCII co the chen (Big5 2 byte -> ASCII 1 byte, cung vung)."""
    end = start + raw_len
    # mo rong den null hoac den chuoi big5 ke tiep
    while end < len(data) and data[end] == 0x20:
        end += 1
    return max(raw_len // 2, raw_len - 2)


def extract_file(path: Path) -> list[dict]:
    data = path.read_bytes()
    entries: list[dict] = []
    seen: set[str] = set()
    for offset, raw, text in extract_big5_runs(data):
        if text in seen:
            continue
        seen.add(text)
        entries.append(
            {
                "id": f"{path.stem}_{offset:06X}",
                "file": path.name,
                "offset": offset,
                "raw_hex": raw.hex(),
                "raw_bytes": len(raw),
                "ascii_max": ascii_budget_after(data, offset, len(raw)),
                "original": text,
                "translated": "",
                "abbrev": "",
                "status": "pending",
            }
        )
    return entries


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract GSE TBL strings to JSON")
    parser.add_argument(
        "tbl_dir",
        nargs="?",
        default=r"D:\Game\GSE\Installed\TBL",
        help="Thu muc chua file .TBL",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="translations/extracted",
        help="Thu muc output JSON",
    )
    parser.add_argument(
        "--files",
        nargs="*",
        default=["MENU.TBL", "ITEM.TBL", "SKILL.TBL", "CLASS.TBL"],
        help="File TBL can trich xuat (phase 1 mac dinh)",
    )
    args = parser.parse_args()

    tbl_dir = Path(args.tbl_dir)
    out_dir = Path(args.output)
    out_dir.mkdir(parents=True, exist_ok=True)

    total = 0
    for name in args.files:
        src = tbl_dir / name
        if not src.exists():
            print(f"SKIP missing: {src}")
            continue
        entries = extract_file(src)
        dest = out_dir / f"{src.stem.lower()}.json"
        dest.write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")
        total += len(entries)
        print(f"{name}: {len(entries)} strings -> {dest}")

    print(f"Total: {total} strings")


if __name__ == "__main__":
    main()
