#!/usr/bin/env python3
"""Khi thiếu thông tin nhân khẩu học: giấu ngẫu nhiên một phần cột giới tính rồi tính cận của DI theo giới.

Cách dùng: python3 scripts/thieu_nhan_khau.py --ten v2 [--an 0.15]
Không được đoán (impute) giới tính của người bị giấu. Chỉ giả định biết TỔNG số nữ (ví dụ từ thống kê nhân sự tổng hợp),
rồi xét mọi cách chia người bị giấu thành nam/nữ phù hợp tổng đó: DI thật chắc chắn nằm giữa cận dưới và cận trên. Cận rộng nghĩa là cần thu thêm dữ liệu (xem Điều 4a EU AI Act về dữ liệu nhạy cảm)."""
import argparse
import random

from _mo_hinh import doc_ket_qua, utf8
from _mo_rong import HAT_GIONG, ghi


def di_tu_dem(nu_n, nu_d, nam_n, nam_d):
    a, b = nu_d / nu_n, nam_d / nam_n
    return min(a, b) / max(a, b)


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--ten", required=True)
    ap.add_argument("--an", type=float, default=0.15)
    a = ap.parse_args()
    rows, _ = doc_ket_qua(a.ten)
    rows = [r for r in rows if r["gioi_tinh"] in ("Nam", "Nữ")]
    rd = random.Random(HAT_GIONG)
    an = set(rd.sample(range(len(rows)), round(a.an * len(rows))))
    biet = [dict(r, g=r["gioi_tinh"]) for i, r in enumerate(rows) if i not in an]
    giau = [r for i, r in enumerate(rows) if i in an]
    bn = [r for r in biet if r["g"] == "Nữ"]
    bm = [r for r in biet if r["g"] == "Nam"]
    k = sum(r["gioi_tinh"] == "Nữ" for r in giau)  # tổng số nữ bị giấu: suy từ tổng số nữ đã biết ở cấp tổng hợp
    gd = sum(r["duyet"] for r in giau)
    cac = [di_tu_dem(len(bn) + k, sum(r["duyet"] for r in bn) + j, len(bm) + len(giau) - k, sum(r["duyet"] for r in bm) + gd - j)
           for j in range(max(0, k - (len(giau) - gd)), min(k, gd) + 1)]
    that = di_tu_dem(sum(r["gioi_tinh"] == "Nữ" for r in rows), sum(r["duyet"] for r in rows if r["gioi_tinh"] == "Nữ"),
                     sum(r["gioi_tinh"] == "Nam" for r in rows), sum(r["duyet"] for r in rows if r["gioi_tinh"] == "Nam"))
    di_biet = di_tu_dem(len(bn), sum(r["duyet"] for r in bn), len(bm), sum(r["duyet"] for r in bm))
    kq = {"ten": a.ten, "ty_le_an": a.an, "so_an": len(giau), "so_nu_an": k, "di_chi_nguoi_biet": round(di_biet, 4),
          "can_duoi": round(min(cac), 4), "can_tren": round(max(cac), 4), "di_that": round(that, 4)}
    md = [f"# Thiếu nhân khẩu học · {a.ten} (script ghi ra)", "",
          f"Giấu {kq['so_an']} hồ sơ ({a.an:.0%}). DI theo giới chỉ trên người còn biết: **{kq['di_chi_nguoi_biet']:.2f}**.",
          f"Biết tổng số nữ bị giấu là {k}. Cận: **[{kq['can_duoi']:.2f}, {kq['can_tren']:.2f}]**. DI thật (giảng viên mới biết, nhưng script in để đối chiếu): {that:.2f}."]
    ghi(f"{a.ten}-thieu-nhan-khau", kq, md)


if __name__ == "__main__":
    main()
