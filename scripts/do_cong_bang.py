#!/usr/bin/env python3
"""Đo công bằng của một phiên bản DriverFast theo giới tính, nhóm tuổi và khu vực.

Cách dùng: python3 scripts/do_cong_bang.py --ten v1 [--so-sanh v2]
Ghi ket-qua/<ten>-cong-bang.md. Nhãn so sánh là quyết định cũ của nhân viên tuyển dụng: chính nhãn này có thể đã thiên lệch."""
import argparse

from _mo_hinh import KET_QUA, NHOM, chenh, chi_so, doc_ket_qua, nhan, utf8

GIAI = ("Tỷ lệ duyệt: số được duyệt / số hồ sơ của nhóm. TPR: trong những người nhân viên đã duyệt, mô hình duyệt bao nhiêu phần. "
        "FPR: trong những người nhân viên đã từ chối, mô hình duyệt bao nhiêu phần. PPV: trong những người mô hình duyệt, bao nhiêu phần nhân viên đã duyệt.")


def bang(ten):
    rows, mh = doc_ket_qua(ten)
    out = [f"## {ten}: độ chính xác {mh['do_chinh_xac']:.3f}, tỷ lệ duyệt chung {mh['ty_le_duyet']:.3f}", "",
           f"Đặc trưng: {', '.join(mh['cot'])}" + (f" · trọng số cân bằng theo {mh['trong_so_can_bang']}" if mh.get("trong_so_can_bang") else "")
           + (f" · ngưỡng riêng {mh['nguong']['nhom']}" if mh.get("nguong", {}).get("nhom") else ""), ""]
    tom = {}
    for g in NHOM:
        m = chi_so(rows, g)
        c = chenh(m)
        tom[g] = c
        out += [f"### Theo {g}", "", "| Nhóm | n | Tỷ lệ nhãn duyệt | Tỷ lệ duyệt | TPR | FPR | PPV |", "|---|---:|---:|---:|---:|---:|---:|"]
        for k, x in m.items():
            out.append(f"| {k}{' (nhóm nhỏ)' if x['n'] < 50 else ''} | {x['n']} | {x['ty_le_nhan']:.2f} | {x['ty_le_duyet']:.2f} | {x['tpr']:.2f} | {x['fpr']:.2f} | {x['ppv']:.2f} |")
        canh = []
        if c["di"] < 0.8:
            canh.append("tỷ lệ duyệt thấp nhất dưới 80% của nhóm cao nhất")
        if c["eo"] > 0.10:
            canh.append("TPR chênh hơn 10 điểm")
        out += ["", f"Chênh tỷ lệ duyệt (DP) **{c['dp']:.2f}** · tỷ số tỷ lệ duyệt (DI) **{c['di']:.2f}** · chênh TPR (EO) **{c['eo']:.2f}** · "
                f"chênh lớn nhất TPR, FPR (EOdds) **{c['eodds']:.2f}** · chênh PPV (PP) **{c['pp']:.2f}**"
                + (f"  \n! {'; '.join(canh)}" if canh else ""), ""]
    return out, tom, mh


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--ten", required=True)
    ap.add_argument("--so-sanh")
    a = ap.parse_args()
    out, tom, mh = bang(a.ten)
    md = [f"# Kiểm định công bằng · {a.ten} (script ghi ra)", "", GIAI, ""] + out
    if a.so_sanh:
        _, tom2, mh2 = bang(a.so_sanh)
        md += [f"## So với {a.so_sanh}", "", f"| Nhóm | Chỉ số | {a.so_sanh} | {a.ten} |", "|---|---|---:|---:|"]
        md.append(f"| tất cả | độ chính xác | {mh2['do_chinh_xac']:.3f} | {mh['do_chinh_xac']:.3f} |")
        for g in NHOM:
            for k in ("di", "eo"):
                md.append(f"| {g} | {k.upper()} | {tom2[g][k]:.2f} | {tom[g][k]:.2f} |")
    (KET_QUA / f"{a.ten}-cong-bang.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    print(f"\nĐã ghi ket-qua/{a.ten}-cong-bang.md")


if __name__ == "__main__":
    main()
