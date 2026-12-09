#!/usr/bin/env python3
"""Chu trình 2: kiểm bảng tính tay trên 20 ứng viên (ngay-10/tinh-tay.md) với du-lieu/hai-muoi-ung-vien.csv.

Cách dùng: python3 scripts/kiem_tinh_tay.py"""
import re
import sys

from _chung import GOC, Bao, doc, dong_gach, trong, utf8

COT = ("so_nguoi", "duyet", "ty_le", "du_dk", "du_dk_duyet", "tpr")
TEN = {"so_nguoi": "Số người", "duyet": "Số được duyệt", "ty_le": "Tỷ lệ duyệt", "du_dk": "Số đủ điều kiện",
       "du_dk_duyet": "Số đủ điều kiện được duyệt", "tpr": "TPR"}


def dung():
    kq = {}
    for r in doc("du-lieu/hai-muoi-ung-vien.csv"):
        n = kq.setdefault(r["gioi_tinh"], dict.fromkeys(COT, 0))
        n["so_nguoi"] += 1
        n["duyet"] += r["mo_hinh"] == "DUYET"
        n["du_dk"] += r["du_dieu_kien"] == "CO"
        n["du_dk_duyet"] += r["du_dieu_kien"] == "CO" and r["mo_hinh"] == "DUYET"
    for n in kq.values():
        n["ty_le"] = n["duyet"] / n["so_nguoi"]
        n["tpr"] = n["du_dk_duyet"] / n["du_dk"]
    return kq


def so(s):
    try:
        return float((s or "").strip().replace(",", ".").rstrip("%"))
    except ValueError:
        return None


def main():
    utf8()
    b = Bao()
    p = GOC / "ngay-10/tinh-tay.md"
    if not p.is_file():
        print("✗ thiếu ngay-10/tinh-tay.md"); return 1
    s = p.read_text(encoding="utf-8")
    dap = dung()
    gap = set()
    for d in s.splitlines():
        o = [x.strip() for x in d.strip().strip("|").split("|")]
        if len(o) != 7 or o[0] not in dap:
            continue
        g = o[0]; gap.add(g)
        for c, v in zip(COT, o[1:]):
            if trong(v):
                b.x(f"{g}: ô “{TEN[c]}” chưa điền"); continue
            x = so(v)
            if x is None:
                b.x(f"{g}: “{TEN[c]}” phải là số (ghi {v})"); continue
            if c in ("ty_le", "tpr") and x > 1:
                x /= 100
            if abs(x - dap[g][c]) > 0.011:
                b.x(f"{g}: “{TEN[c]}” chưa đúng: đếm lại trong hai-muoi-ung-vien.csv")
    for g in dap:
        if g not in gap:
            b.x(f"thiếu dòng {g} trong bảng")
    for nhan in ("Theo tỷ lệ duyệt ngang nhau, mô hình có công bằng không, vì sao",
                 "Theo cơ hội ngang nhau (TPR), mô hình có công bằng không, vì sao"):
        v = dong_gach(s, nhan)
        if trong(v):
            b.x(f"chưa trả lời: {nhan}")
    v = dong_gach(s, "Theo cơ hội ngang nhau (TPR), mô hình có công bằng không, vì sao")
    if v and not trong(v) and not re.search(r"\bkhông\b", v, re.I):
        b.w("theo TPR, hai nhóm có ngang nhau không? So lại hai con số TPR")
    return b.ket("tinh-tay.md")


if __name__ == "__main__":
    sys.exit(main())
