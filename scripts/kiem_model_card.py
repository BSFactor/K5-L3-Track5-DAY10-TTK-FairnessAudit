#!/usr/bin/env python3
"""Capstone Ngày 10: soát model card DriverFast (capstone/khung-ai/model-card.md).

Đủ mười mục, chủ hệ thống là chức danh nghiệp vụ, bảng kết quả theo nhóm khớp ket-qua/v2-*,
bản tóm tắt cho ứng viên viết bằng lời thường.
Cách dùng: python3 scripts/kiem_model_card.py [ĐƯỜNG_DẪN]"""
import re
import sys
from pathlib import Path

from _chung import CHI_SO, GOC, Bao, dong_gach, la_custodian, muc, trong, utf8

MUC = ("1. Chi tiết mô hình", "2. Mục đích sử dụng", "3. Nhóm người được đánh giá", "4. Chỉ số", "5. Dữ liệu đánh giá",
       "6. Dữ liệu huấn luyện", "7. Kết quả theo nhóm", "8. Cân nhắc đạo đức", "9. Khuyến cáo và giới hạn", "10. Tóm tắt cho ứng viên")
SAI_SO = 0.02


def nhom_v2():
    try:
        import _mo_hinh
        rows, _ = _mo_hinh.doc_ket_qua("v2")
    except SystemExit:
        return None
    out = []
    for nh in _mo_hinh.NHOM:
        for k, x in _mo_hinh.chi_so(rows, nh).items():
            out.append((k, x))
    return out


def so(s):
    try:
        return float(s.replace(",", ".").rstrip("%"))
    except ValueError:
        return None


def main():
    utf8()
    b = Bao()
    p = Path(sys.argv[1]) if len(sys.argv) > 1 else GOC / "capstone/khung-ai/model-card.md"
    if not p.is_file():
        print(f"✗ thiếu {p}"); return 1
    s = p.read_text(encoding="utf-8")
    for m in MUC:
        d = muc(s, m)
        if d is None:
            b.x(f"thiếu mục “{m}”")
        elif trong(d) or "…" in d:
            b.x(f"mục “{m}” còn ô chưa điền")
    d1 = muc(s, MUC[0]) or ""
    chu = dong_gach(d1, "Chủ hệ thống (chức danh nghiệp vụ)")
    if la_custodian(chu):
        b.x(f"chủ hệ thống “{chu}” là bên kỹ thuật; ghi chức danh nghiệp vụ")
    d2 = muc(s, MUC[1]) or ""
    if trong(dong_gach(d2, "Không được dùng cho")):
        b.x("mục 2: ghi rõ không được dùng cho việc gì")
    d4 = muc(s, MUC[3]) or ""
    if d4 and not (any(re.search(rf"\b{c}\b", d4) for c in CHI_SO) or re.search(r"tỷ (lệ|số) duyệt|TPR|cơ hội ngang", d4, re.I)):
        b.w("mục 4: nêu chỉ số công bằng chính và ngưỡng")
    # Bảng kết quả theo nhóm
    d7 = muc(s, MUC[6]) or ""
    dong = []
    for d in d7.splitlines():
        o = [x.strip() for x in d.strip().strip("|").split("|")]
        if len(o) >= 4 and o[0] not in ("Nhóm",) and not set(o[0]) <= set("-: ") and not trong(o[0]):
            dong.append(o)
    if len(dong) < 4:
        b.x("mục 7: cần ít nhất 4 nhóm có số liệu (theo giới tính và theo khu vực hay tuổi)")
    ref = nhom_v2()
    if ref is None:
        b.w("chưa có ket-qua/v2-du-doan.csv nên chưa đối chiếu được bảng mục 7")
    else:
        for o in dong:
            n, tl, tpr = so(o[1]), so(o[2]), so(o[3])
            if n is None or tl is None or tpr is None:
                b.x(f"mục 7, nhóm {o[0]}: n, tỷ lệ duyệt, TPR phải là số"); continue
            khop = [x for _, x in ref if x["n"] == int(n)]
            if not khop:
                b.x(f"mục 7, nhóm {o[0]}: n = {int(n)} không phải cỡ nhóm nào trong dữ liệu đánh giá")
            elif not any(abs(x["ty_le_duyet"] - tl) <= SAI_SO and abs(x["tpr"] - tpr) <= SAI_SO for x in khop):
                b.x(f"mục 7, nhóm {o[0]}: tỷ lệ duyệt hay TPR không khớp ket-qua/v2 (xem ket-qua/v2-cong-bang.md)")
            if n < 50 and "nhỏ" not in (o[4] if len(o) > 4 else "").lower():
                b.w(f"mục 7, nhóm {o[0]}: chỉ {int(n)} người, ghi chú là nhóm nhỏ")
    d10 = muc(s, MUC[9]) or ""
    if re.search(r"\d+[.,]\d\d|\bTPR\b|\bSHAP\b|log-?odds|\bDI\b|\bEO\b", d10):
        b.x("mục 10: bản cho ứng viên còn số thập phân hay thuật ngữ: viết bằng lời thường")
    if d10 and not re.search(r"khiếu nại|xem xét lại|liên hệ|phản hồi", d10, re.I):
        b.w("mục 10: cho ứng viên biết cách yêu cầu xem xét lại hay khiếu nại")
    if d10 and not re.search(r"nhân viên|con người|người", d10, re.I):
        b.w("mục 10: nói rõ ai quyết định cuối cùng")
    return b.ket("model-card.md")


if __name__ == "__main__":
    sys.exit(main())
