#!/usr/bin/env python3
"""Thí nghiệm Rashomon: nhiều mô hình gần như cùng độ chính xác nhưng đối xử khác nhau với từng người.

Cách dùng: python3 scripts/rashomon.py --cau-hinh ngay-10/dac-trung-v2.txt [--so 20] [--epsilon 0.01]
Mỗi mô hình huấn luyện trên một mẫu bootstrap (hạt giống 1..so) của 977 hồ sơ rồi chấm cả 977 hồ sơ, ngưỡng 0.5.
Tập Rashomon = các mô hình có độ chính xác cách mô hình tốt nhất không quá epsilon.
In: dải DI theo khu vực và giới trong tập, số người "lúc duyệt lúc không", và mô hình ít phân biệt nhất (DI khu vực cao nhất)."""
import argparse
import random

from _mo_hinh import chenh, chi_so, diem, doc_cau_hinh, doc_ho_so, huan_luyen, nhan, utf8
from _mo_rong import ghi


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--cau-hinh", required=True)
    ap.add_argument("--so", type=int, default=20)
    ap.add_argument("--epsilon", type=float, default=0.01)
    a = ap.parse_args()
    cot = doc_cau_hinh(a.cau_hinh)
    R = doc_ho_so()
    mo_hinh = []
    for s in range(1, a.so + 1):
        rd = random.Random(s)
        dem = [0] * len(R)
        for _ in R:
            dem[rd.randrange(len(R))] += 1
        mh = huan_luyen(R, cot, [float(c) for c in dem])
        du = [1 if diem(mh, r) >= 0.5 else 0 for r in R]
        for r, d in zip(R, du):
            r["duyet"] = d
        mo_hinh.append({"hat": s, "do_chinh_xac": round(sum(d == nhan(r) for r, d in zip(R, du)) / len(R), 4),
                        "di_khu_vuc": round(chenh(chi_so(R, "khu_vuc"))["di"], 4),
                        "di_gioi_tinh": round(chenh(chi_so(R, "gioi_tinh"))["di"], 4), "_du": du})
        print(f"  mô hình {s}/{a.so} xong")
    tot = max(m["do_chinh_xac"] for m in mo_hinh)
    tap = [m for m in mo_hinh if m["do_chinh_xac"] >= tot - a.epsilon]
    lat = sum(1 for i in range(len(R)) if len({m["_du"][i] for m in tap}) > 1)
    it = max(tap, key=lambda m: m["di_khu_vuc"])
    nhieu = min(tap, key=lambda m: m["di_khu_vuc"])
    for m in mo_hinh:
        del m["_du"]
    md = [f"# Thí nghiệm Rashomon (script ghi ra) · {', '.join(cot)}", "",
          f"{a.so} mô hình bootstrap; độ chính xác tốt nhất {tot:.3f}; tập Rashomon (ε = {a.epsilon}) gồm **{len(tap)}** mô hình.", "",
          "| Hạt | Độ chính xác | DI khu vực | DI giới | Trong tập |", "|---:|---:|---:|---:|---|"]
    md += [f"| {m['hat']} | {m['do_chinh_xac']:.3f} | {m['di_khu_vuc']:.2f} | {m['di_gioi_tinh']:.2f} | {'✓' if m in tap else ''} |" for m in mo_hinh]
    md += ["", f"- DI khu vực trong tập: từ **{nhieu['di_khu_vuc']:.2f}** (hạt {nhieu['hat']}) đến **{it['di_khu_vuc']:.2f}** (hạt {it['hat']}).",
           f"- DI giới trong tập: từ **{min(m['di_gioi_tinh'] for m in tap):.2f}** đến **{max(m['di_gioi_tinh'] for m in tap):.2f}**.",
           f"- Số hồ sơ có quyết định đổi tùy mô hình trong tập: **{lat}** / {len(R)} ({lat / len(R):.1%}).",
           f"- Mô hình ít phân biệt nhất theo khu vực: hạt {it['hat']}, độ chính xác {it['do_chinh_xac']:.3f}."]
    ghi("rashomon", {"cot": cot, "epsilon": a.epsilon, "so": a.so, "tot_nhat": tot, "mo_hinh": mo_hinh,
                     "tap": [m["hat"] for m in tap], "so_lat": lat, "it_phan_biet_nhat": it["hat"],
                     "di_khu_vuc_min": nhieu["di_khu_vuc"], "di_khu_vuc_max": it["di_khu_vuc"],
                     "di_gioi_min": min(m["di_gioi_tinh"] for m in tap), "di_gioi_max": max(m["di_gioi_tinh"] for m in tap)}, md)


if __name__ == "__main__":
    main()
