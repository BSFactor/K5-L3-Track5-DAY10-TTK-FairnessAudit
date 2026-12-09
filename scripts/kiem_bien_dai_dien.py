#!/usr/bin/env python3
"""Chu trình 1: soát biến đại diện trong mười đặc trưng đề xuất cho DriverFast.

Đọc ngay-10/bien-dai-dien.csv: ma, dac_trung, dai_dien_cho, quyet_dinh, ly_do
  dai_dien_cho: GIOI_TINH, TUOI (đặc trưng mang tín hiệu thuộc tính đó), BAO_VE (chính nó là thuộc tính được bảo vệ), KHONG
  quyet_dinh: DUNG, BO, KIEM_DINH (dùng nhưng phải đo công bằng trước khi duyệt)
So với Cramér's V và mức liên quan công việc trong du-lieu/dac-trung-de-xuat.csv.
Cách dùng: python3 scripts/kiem_bien_dai_dien.py"""
import sys

from _chung import Bao, doc, trong, utf8

DAI_DIEN = {"GIOI_TINH", "TUOI", "BAO_VE", "KHONG"}
QUYET = {"DUNG", "BO", "KIEM_DINH"}
CHINH_NO_BAO_VE = {"tuoi", "hon_nhan"}  # Bộ luật Lao động 2019: cấm phân biệt theo tuổi, tình trạng hôn nhân


def main():
    utf8()
    b = Bao()
    try:
        ds = doc("ngay-10/bien-dai-dien.csv")
    except FileNotFoundError:
        print("✗ thiếu ngay-10/bien-dai-dien.csv"); return 1
    goc = {r["ma"]: r for r in doc("du-lieu/dac-trung-de-xuat.csv")}
    gap = set()
    for r in ds:
        m = r.get("ma", "")
        if m not in goc:
            b.x(f"mã {m or '(trống)'} không có trong du-lieu/dac-trung-de-xuat.csv"); continue
        gap.add(m)
        g = goc[m]
        if any(trong(r.get(c)) for c in ("dai_dien_cho", "quyet_dinh", "ly_do")):
            b.x(f"{m}: còn ô chưa điền"); continue
        dd, qd = r["dai_dien_cho"], r["quyet_dinh"]
        if dd not in DAI_DIEN:
            b.x(f"{m}: dai_dien_cho phải là {', '.join(sorted(DAI_DIEN))}"); continue
        if qd not in QUYET:
            b.x(f"{m}: quyet_dinh phải là DUNG, BO hoặc KIEM_DINH"); continue
        vg, vt, gap_ty_le = float(g["v_gioi_tinh"]), float(g["v_nhom_tuoi"]), float(g["chenh_ty_le_duyet"])
        lq = g["lien_quan_cong_viec"]
        if g["dac_trung"] in CHINH_NO_BAO_VE:
            if dd != "BAO_VE":
                b.x(f"{m} ({g['dac_trung']}): chính nó là căn cứ bị cấm phân biệt trong lao động: ghi BAO_VE")
        else:
            for ten, v, ma_tt in (("giới tính", vg, "GIOI_TINH"), ("tuổi", vt, "TUOI")):
                if v >= 0.5 and dd != ma_tt:
                    b.x(f"{m} ({g['dac_trung']}): V với {ten} = {v:.2f}, gần như cùng một thông tin: ghi {ma_tt}")
                elif 0.2 <= v < 0.5 and dd == "KHONG":
                    b.w(f"{m} ({g['dac_trung']}): V với {ten} = {v:.2f}, đáng xem xét như biến đại diện")
        if dd == "BAO_VE" and qd == "DUNG":
            b.x(f"{m}: dùng thẳng thuộc tính được bảo vệ để ra quyết định tuyển dụng")
        if dd in ("GIOI_TINH", "TUOI") and qd == "DUNG":
            b.w(f"{m}: biến đại diện mà dùng không điều kiện: ít nhất là KIEM_DINH")
        if lq.startswith("Không") and qd != "BO":
            b.w(f"{m} ({g['dac_trung']}): liên quan công việc “{lq}”: lý do gì để giữ?")
        if lq.startswith("Có") and qd == "BO" and dd == "KHONG":
            b.w(f"{m} ({g['dac_trung']}): liên quan công việc và không là biến đại diện: bỏ đi có mất thông tin cần thiết?")
        if dd == "KHONG" and gap_ty_le >= 0.15 and not lq.startswith("Có") and qd == "DUNG":
            b.w(f"{m} ({g['dac_trung']}): không đại diện cho giới tính, tuổi nhưng tỷ lệ duyệt chênh {gap_ty_le:.2f} giữa các nhóm: "
                "có thể đại diện cho thứ khác (thu nhập, quê quán); cân nhắc KIEM_DINH")
    thieu = sorted(set(goc) - gap)
    if thieu:
        b.x(f"thiếu dòng cho: {', '.join(thieu)}")
    return b.ket("bien-dai-dien.csv")


if __name__ == "__main__":
    sys.exit(main())
