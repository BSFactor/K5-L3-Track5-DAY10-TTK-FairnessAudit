#!/usr/bin/env python3
"""Chu trình 3: soát thư từ chối cho hồ sơ H01232 (ngay-10/thu-tu-choi.md).

Thư cho ứng viên: lời thường, không số SHAP, không thuật ngữ; điều gì sẽ đổi kết quả phải là điều người đó làm được.
Cách dùng: python3 scripts/kiem_thu_tu_choi.py"""
import re
import sys

from _chung import GOC, TU_BAO_VE, Bao, dong_gach, trong, utf8

THUAT_NGU = re.compile(r"shap|lime|log-?odds|đặc trưng|feature|mô hình hồi quy|trọng số|ngưỡng 0|xác suất", re.I)
SO_LE = re.compile(r"[-−+]?\d+[.,]\d\d")


def soat_thu(b, nhan, v):
    if SO_LE.search(v):
        b.x(f"{nhan}: có số thập phân (điểm hay giá trị SHAP): viết bằng lời thường")
    if THUAT_NGU.search(v):
        b.w(f"{nhan}: có thuật ngữ kỹ thuật ứng viên khó hiểu")


def main():
    utf8()
    b = Bao()
    p = GOC / "ngay-10/thu-tu-choi.md"
    if not p.is_file():
        print("✗ thiếu ngay-10/thu-tu-choi.md"); return 1
    s = p.read_text(encoding="utf-8")
    ly_do = []
    for nhan in ("Lý do 1", "Lý do 2", "Điều gì sẽ đổi kết quả"):
        v = dong_gach(s, nhan)
        if trong(v):
            b.x(f"chưa điền: {nhan}"); continue
        soat_thu(b, nhan, v)
        if nhan.startswith("Lý do"):
            ly_do.append(v)
            if TU_BAO_VE.search(v):
                b.w(f"{nhan} nhắc tới nơi ở, tuổi, giới tính hay điện thoại: công ty có thể viết lý do này vào thư không? "
                    "Nếu đó là lý do thật, ghi vào dòng cho Ủy ban")
        elif TU_BAO_VE.search(v):
            b.x("Điều gì sẽ đổi kết quả: chỉ đưa ra thay đổi ứng viên làm được (không chuyển nhà, đổi điện thoại, đổi tuổi)")
    ub = dong_gach(s, "Điều Ủy ban cần biết")
    if trong(ub):
        b.x("chưa điền: Điều Ủy ban cần biết (lý do thật nhưng không viết được vào thư)")
    elif not re.search(r"khu vực|tỉnh lân cận|nơi (ở|sống)", ub, re.I):
        b.w("Điều Ủy ban cần biết: xem lại đóng góp lớn nhất trong giai-thich-h01232.md")
    return b.ket("thu-tu-choi.md")


if __name__ == "__main__":
    sys.exit(main())
