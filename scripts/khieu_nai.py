#!/usr/bin/env python3
"""Kiểm tra đường khiếu nại (actionable recourse, Ustun và cộng sự 2019) cho người bị mô hình từ chối.

Cách dùng: python3 scripts/khieu_nai.py --ten v2
Dùng mô hình toàn bộ trong ket-qua/<ten>-mo-hinh.json. Chỉ xét thứ ứng viên tự thay đổi được:
  (a) thi lại bài kiểm tra: cần thêm bao nhiêu điểm (tối đa 100);
  (b) khai số năm kinh nghiệm nếu đang bỏ trống: khai đúng số năm thật có đủ để được duyệt không
      (dữ liệu không có số năm thật, nên script thử mức 3 năm, tức mức trung vị của người có khai).
Không bao giờ thay đổi giới tính, tuổi, khu vực, hôn nhân, thiết bị hay lịch sử vi phạm.
Gánh nặng (burden) = số điểm trung bình phải thêm, so giữa các nhóm."""
import argparse
import math

from _mo_hinh import NHOM, doc_ho_so, doc_ket_qua, ma_hoa, nguong_cho, utf8
from _mo_rong import ghi

KN_THU = "3"


def z(mh, r):
    x = ma_hoa(r, mh["cot"])
    return mh["chan"] + sum(mh["trong_so"][k] * x[k][1] for k in mh["trong_so"])


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--ten", required=True)
    a = ap.parse_args()
    _, mh = doc_ket_qua(a.ten)
    t = mh["nguong"]
    nh = t.get("nhom")
    t = {"mac_dinh": t["mac_dinh"], "nhom": tuple(nh) if nh else None}
    w_diem = mh["trong_so"].get("diem_bai_test", 0.0)
    ds = []
    for r in doc_ho_so():
        can = math.log(nguong_cho(r, t) / (1 - nguong_cho(r, t)))
        zr = z(mh, r)
        if zr >= can:
            continue
        d = {"ma_ho_so": r["ma_ho_so"], "gioi_tinh": r["gioi_tinh"], "khu_vuc": r["khu_vuc"], "nhom_tuoi": NHOM["nhom_tuoi"](r)}
        them = math.ceil((can - zr) / w_diem * 10 - 1e-9) if w_diem > 0 else None
        d["them_diem"] = them if them is not None and int(r["diem_bai_test"]) + them <= 100 else None
        if "nam_kinh_nghiem" in mh["cot"] and r["nam_kinh_nghiem"] == "":
            d["khai_kinh_nghiem_du"] = z(mh, dict(r, nam_kinh_nghiem=KN_THU)) >= can
        ds.append(d)
    md = [f"# Đường khiếu nại · {a.ten} (script ghi ra)", "",
          f"{len(ds)} hồ sơ bị mô hình toàn bộ từ chối. Thứ tự đổi được: điểm bài kiểm tra; khai kinh nghiệm nếu đang trống.", "",
          "| Theo | Nhóm | Bị từ chối | Không có đường (dù 100 điểm) | Điểm phải thêm, trung bình | Khai kinh nghiệm là đủ |",
          "|---|---|---:|---:|---:|---:|"]
    tom = {}
    for g in ("gioi_tinh", "khu_vuc"):
        for k in sorted({d[g] for d in ds}):
            v = [d for d in ds if d[g] == k]
            co = [d["them_diem"] for d in v if d["them_diem"] is not None]
            kn = [d for d in v if d.get("khai_kinh_nghiem_du")]
            s = {"bi_tu_choi": len(v), "khong_co_duong": len(v) - len(co),
                 "them_diem_tb": round(sum(co) / len(co), 2) if co else None, "khai_kn_du": len(kn)}
            tom[f"{g}={k}"] = s
            md.append(f"| {g} | {k} | {s['bi_tu_choi']} | {s['khong_co_duong']} | "
                      f"{s['them_diem_tb'] if s['them_diem_tb'] is not None else '—'} | {s['khai_kn_du']} |")
    ghi(f"{a.ten}-khieu-nai", {"ten": a.ten, "tom_tat": tom, "ho_so": ds}, md)


if __name__ == "__main__":
    main()
