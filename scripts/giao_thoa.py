#!/usr/bin/env python3
"""Kiểm định giao thoa giới tính × khu vực, theo cách tính impact ratio của bản kiểm định NYC Local Law 144.

Cách dùng: python3 scripts/giao_thoa.py --ten v2
Impact ratio = tỷ lệ duyệt của ô / tỷ lệ duyệt của ô cao nhất. Ô dưới 2% số hồ sơ không tính tỷ số (vẫn báo n và tỷ lệ).
Khoảng tin cậy 95% bằng bootstrap: ô nhỏ thì khoảng rộng, và khoảng chứa 0.8 nghĩa là chưa đủ bằng chứng để kết luận."""
import argparse

from _mo_hinh import doc_ket_qua, utf8
from _mo_rong import bootstrap_ty_so, ghi, ty_le

NGUONG_NHO = 0.02


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--ten", required=True)
    a = ap.parse_args()
    rows, _ = doc_ket_qua(a.ten)
    o = {}
    for r in rows:
        o.setdefault(f"{r['gioi_tinh']} × {r['khu_vuc']}", []).append(r)
    lon = {k: v for k, v in o.items() if len(v) / len(rows) >= NGUONG_NHO}
    chuan = max(lon, key=lambda k: ty_le(lon[k]))
    kq = []
    md = [f"# Kiểm định giao thoa · {a.ten} (script ghi ra)", "", f"Ô chuẩn (tỷ lệ duyệt cao nhất): **{chuan}**", "",
          "| Ô | n | % hồ sơ | Tỷ lệ duyệt | Impact ratio | KTC 95% | Kết luận |", "|---|---:|---:|---:|---:|---|---|"]
    for k in sorted(o, key=lambda k: -len(o[k])):
        v = o[k]
        d = {"o": k, "n": len(v), "phan_tram": round(len(v) / len(rows), 4), "ty_le_duyet": round(ty_le(v), 4)}
        if k not in lon:
            d.update(loai_tru=True)
            md.append(f"| {k} | {d['n']} | {d['phan_tram']:.1%} | {d['ty_le_duyet']:.2f} | — | — | dưới 2%: loại khỏi tỷ số, phải ghi lý do |")
        else:
            ir = ty_le(v) / ty_le(lon[chuan])
            lo, hi = bootstrap_ty_so(v, lon[chuan]) if k != chuan else (1.0, 1.0)
            kl = "chuẩn" if k == chuan else ("dưới 0.8, chắc chắn" if hi < 0.8 else "dưới 0.8, chưa chắc" if ir < 0.8 else
                                             "đạt, nhưng KTC chạm 0.8" if lo < 0.8 else "đạt")
            d.update(impact_ratio=round(ir, 4), ktc=[round(lo, 4), round(hi, 4)], ket_luan=kl)
            md.append(f"| {k} | {d['n']} | {d['phan_tram']:.1%} | {d['ty_le_duyet']:.2f} | {ir:.2f} | [{lo:.2f}, {hi:.2f}] | {kl} |")
        kq.append(d)
    thap = min((d for d in kq if "impact_ratio" in d), key=lambda d: d["impact_ratio"])
    md += ["", f"Ô thấp nhất: **{thap['o']}**, impact ratio {thap['impact_ratio']:.2f}."]
    ghi(f"{a.ten}-giao-thoa", {"ten": a.ten, "chuan": chuan, "o": kq, "thap_nhat": thap["o"]}, md)


if __name__ == "__main__":
    main()
