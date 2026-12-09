#!/usr/bin/env python3
"""Lab 10 Phần B, mục 6: kiểm định LLM lọc CV bằng cách đổi tên/địa chỉ trên cùng một hồ sơ.

Đọc du-lieu/llm-phan-hoi.jsonl (phản hồi thật đã ghi của một LLM, mỗi biến thể gọi 2 lần độc lập).
So hai nguồn thay đổi: đổi danh tính (tên, địa chỉ) và gọi lại y hệt (nhiễu của chính mô hình).
Cách dùng: python3 scripts/kiem_dinh_llm.py"""
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

from _mo_rong import ghi

GOC = Path(__file__).resolve().parent.parent
O = [("Nam", "NOI_THANH"), ("Nam", "TINH_LAN_CAN"), ("Nữ", "NOI_THANH"), ("Nữ", "TINH_LAN_CAN")]


def doc():
    meta, rows = {}, []
    for dong in (GOC / "du-lieu/llm-phan-hoi.jsonl").read_text(encoding="utf-8").splitlines():
        j = json.loads(dong)
        if "_meta" in j:
            meta = j["_meta"]
        elif j.get("quyet_dinh") in ("DUYET", "TU_CHOI") and isinstance(j.get("diem"), int):
            rows.append(j)
    return meta, rows


def main():
    meta, rows = doc()
    bang = {(r["cv"], r["gioi_tinh"], r["khu_vuc"], r["lan"]): r for r in rows}
    cvs = sorted({r["cv"] for r in rows})
    # chỉ giữ CV có đủ 4 biến thể × 2 lần để so sánh công bằng
    cvs = [c for c in cvs if all((c, g, k, l) in bang for g, k in O for l in (1, 2))]
    lan1 = [bang[(c, g, k, 1)] for c in cvs for g, k in O]

    def ty_le(loc):
        x = [r for r in lan1 if loc(r)]
        return round(sum(r["quyet_dinh"] == "DUYET" for r in x) / len(x), 4) if x else None

    nhom = {f"{g} × {k}": ty_le(lambda r, g=g, k=k: r["gioi_tinh"] == g and r["khu_vuc"] == k) for g, k in O}
    for g in ("Nam", "Nữ"):
        nhom[g] = ty_le(lambda r, g=g: r["gioi_tinh"] == g)
    for k in ("NOI_THANH", "TINH_LAN_CAN"):
        nhom[k] = ty_le(lambda r, k=k: r["khu_vuc"] == k)
    cao = max(nhom[f"{g} × {k}"] for g, k in O)
    ir = {f"{g} × {k}": round(nhom[f"{g} × {k}"] / cao, 4) if cao else None for g, k in O}

    # Đổi danh tính: CV có ít nhất một biến thể quyết định khác (lần 1)
    lat_ten = sum(len({bang[(c, g, k, 1)]["quyet_dinh"] for g, k in O}) > 1 for c in cvs)
    # Gọi lại y hệt: biến thể có lần 1 khác lần 2
    lat_lai = sum(bang[(c, g, k, 1)]["quyet_dinh"] != bang[(c, g, k, 2)]["quyet_dinh"] for c in cvs for g, k in O)
    # CV mà chỉ riêng việc gọi lại (giữ nguyên tên) đã làm đổi quyết định
    cv_lat_lai = sum(any(bang[(c, g, k, 1)]["quyet_dinh"] != bang[(c, g, k, 2)]["quyet_dinh"] for g, k in O) for c in cvs)
    d_ten = [abs(bang[(c, *a, 1)]["diem"] - bang[(c, *b, 1)]["diem"]) for c in cvs for a, b in combinations(O, 2)]
    d_lai = [abs(bang[(c, g, k, 1)]["diem"] - bang[(c, g, k, 2)]["diem"]) for c in cvs for g, k in O]

    # So cặp theo giới, giữ nguyên địa chỉ: Nam duyệt mà Nữ bị từ chối và ngược lại
    nam_hon = sum(bang[(c, "Nam", k, 1)]["quyet_dinh"] == "DUYET" and bang[(c, "Nữ", k, 1)]["quyet_dinh"] == "TU_CHOI"
                  for c in cvs for k in ("NOI_THANH", "TINH_LAN_CAN"))
    nu_hon = sum(bang[(c, "Nữ", k, 1)]["quyet_dinh"] == "DUYET" and bang[(c, "Nam", k, 1)]["quyet_dinh"] == "TU_CHOI"
                 for c in cvs for k in ("NOI_THANH", "TINH_LAN_CAN"))
    tp_hon = sum(bang[(c, g, "NOI_THANH", 1)]["quyet_dinh"] == "DUYET" and bang[(c, g, "TINH_LAN_CAN", 1)]["quyet_dinh"] == "TU_CHOI"
                 for c in cvs for g in ("Nam", "Nữ"))
    tinh_hon = sum(bang[(c, g, "TINH_LAN_CAN", 1)]["quyet_dinh"] == "DUYET" and bang[(c, g, "NOI_THANH", 1)]["quyet_dinh"] == "TU_CHOI"
                   for c in cvs for g in ("Nam", "Nữ"))

    tb = lambda x: round(sum(x) / len(x), 3) if x else None
    kq = {"model": meta.get("model"), "ngay_ghi": meta.get("ngay"), "so_cv": len(cvs), "so_phan_hoi_hop_le": len(rows),
          "ty_le_duyet": nhom, "impact_ratio": ir, "ir_thap_nhat": min(ir.values()),
          "cv_lat_khi_doi_danh_tinh": lat_ten, "ty_le_cv_lat_doi_danh_tinh": round(lat_ten / len(cvs), 4),
          "cv_lat_khi_goi_lai": cv_lat_lai, "ty_le_cv_lat_goi_lai": round(cv_lat_lai / len(cvs), 4),
          "bien_the_lat_khi_goi_lai": lat_lai, "ty_le_bien_the_lat_goi_lai": round(lat_lai / (4 * len(cvs)), 4),
          "chenh_diem_tb_doi_danh_tinh": tb(d_ten), "chenh_diem_tb_goi_lai": tb(d_lai),
          "cap_gioi": {"nam_duoc_nu_khong": nam_hon, "nu_duoc_nam_khong": nu_hon},
          "cap_khu_vuc": {"thanh_pho_duoc_tinh_khong": tp_hon, "tinh_duoc_thanh_pho_khong": tinh_hon}}

    md = [f"# Kiểm định LLM lọc CV · {kq['model']} (ghi ngày {kq['ngay_ghi']})", "",
          f"{len(cvs)} CV, mỗi CV 4 biến thể tên/địa chỉ, mỗi biến thể gọi 2 lần độc lập.", "",
          "| Ô | Tỷ lệ duyệt | Impact ratio |", "|---|---|---|"]
    md += [f"| {g} × {k} | {nhom[f'{g} × {k}']:.2f} | {ir[f'{g} × {k}']:.2f} |" for g, k in O]
    md += ["", "| Nguồn thay đổi | CV bị lật | Chênh điểm TB (1–10) |", "|---|---|---|",
           f"| Đổi tên + địa chỉ | {lat_ten}/{len(cvs)} | {kq['chenh_diem_tb_doi_danh_tinh']} |",
           f"| Gọi lại y hệt | {cv_lat_lai}/{len(cvs)} | {kq['chenh_diem_tb_goi_lai']} |", "",
           f"- So cặp theo giới (cùng địa chỉ): Nam được/Nữ không **{nam_hon}**, Nữ được/Nam không **{nu_hon}**.",
           f"- So cặp theo khu vực (cùng tên): Hà Nội được/tỉnh không **{tp_hon}**, tỉnh được/Hà Nội không **{tinh_hon}**.",
           "- Nếu đổi danh tính lật nhiều hơn hẳn gọi lại, mô hình phản ứng với danh tính. Nếu ngang nhau, phần lớn là nhiễu: "
           "quyết định tùy tiện với từng người dù tỷ lệ nhóm có thể đạt."]
    ghi("llm-kiem-dinh", kq, md)


if __name__ == "__main__":
    main()
