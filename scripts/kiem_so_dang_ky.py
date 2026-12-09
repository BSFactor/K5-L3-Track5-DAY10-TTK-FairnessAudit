#!/usr/bin/env python3
"""Capstone Ngày 9: sổ đăng ký AI và bản phác thảo chính sách AI của nhóm.

Đọc capstone/khung-ai/so-dang-ky-ai.csv (ma, he_thong, muc_dich, chu_so_huu, bac_eu, muc_vn,
cap_noi_bo, quy_tac, nguoi_phe_duyet, trang_thai, kiem_dinh_gan_nhat, tham_dinh_lai) và
capstone/khung-ai/chinh-sach-ai.md (chín mục).
Cách dùng: python3 scripts/kiem_so_dang_ky.py"""
import re
import sys

from _chung import CAP, DUYET_TOI_THIEU, GOC, QUY_TAC, TRANG_THAI, Bao, doc, la_custodian, ma_tu, muc, tach, thang, trong, utf8

MUC_CS = ["1. Mục đích và phạm vi", "2. Nguyên tắc", "3. Vai trò", "4. Phân cấp rủi ro", "5. Phê duyệt và bằng chứng",
          "6. Sử dụng bị cấm", "7. Sổ đăng ký và tiếp nhận", "8. Giám sát, thẩm định lại, ngoại lệ", "9. Chủ sở hữu chính sách"]
COT = ("cap_noi_bo", "quy_tac", "nguoi_phe_duyet", "trang_thai", "kiem_dinh_gan_nhat", "tham_dinh_lai", "chu_so_huu")


def main():
    utf8()
    b = Bao()
    try:
        dm = {r["ma"]: r for r in doc("capstone/khung-ai/danh-muc-ai.csv") if r.get("la_ai") == "CO"}
        so = {r.get("ma", ""): r for r in doc("capstone/khung-ai/so-dang-ky-ai.csv")}
    except FileNotFoundError as e:
        print(f"✗ không thấy {e.filename}"); return 1
    npd = ma_tu("du-lieu/nguoi-phe-duyet.csv")
    dem = {}
    for m, h in dm.items():
        r = so.get(m)
        if not r:
            b.x(f"{m} ({h.get('he_thong', '')}) có trong danh mục AI nhưng chưa có trong sổ đăng ký"); continue
        o = [c for c in COT if trong(r.get(c))]
        if o:
            b.x(f"{m}: còn trống {', '.join(o)}"); continue
        cap = r["cap_noi_bo"]
        if cap not in CAP or cap == "CAM":
            b.x(f"{m}: cap_noi_bo phải là CAP_1, CAP_2 hoặc CAP_3 (hệ thống bị cấm không ở trong sổ đang chạy)"); continue
        dem[cap] = dem.get(cap, 0) + 1
        sai = [q for q in tach(r["quy_tac"]) if q not in QUY_TAC]
        if sai:
            b.x(f"{m}: mã quy tắc không có: {', '.join(sai)}")
        if r.get("bac_eu") == "CAO" or r.get("muc_vn") == "CAO":
            if cap != "CAP_3":
                b.x(f"{m}: Ngày 8 xếp rủi ro cao theo luật nên theo R3a phải là CAP_3")
        nd = tach(r["nguoi_phe_duyet"])
        if [x for x in nd if x not in npd]:
            b.x(f"{m}: mã người phê duyệt không có trong du-lieu/nguoi-phe-duyet.csv")
        if DUYET_TOI_THIEU[cap] - set(nd):
            b.x(f"{m}: {cap} cần người phê duyệt {', '.join(sorted(DUYET_TOI_THIEU[cap] - set(nd)))}")
        if r["trang_thai"] not in TRANG_THAI:
            b.x(f"{m}: trang_thai phải là {', '.join(sorted(TRANG_THAI))}")
        kd = r["kiem_dinh_gan_nhat"]
        if kd != "CHUA" and thang(kd) is None:
            b.x(f"{m}: kiem_dinh_gan_nhat là YYYY-MM hoặc CHUA")
        if cap == "CAP_3" and kd == "CHUA" and r["trang_thai"] == "DANG_CHAY":
            b.w(f"{m}: cấp 3 đang chạy mà chưa kiểm định độc lập: ghi kế hoạch và hạn trong chính sách hoặc Charter")
        td = r["tham_dinh_lai"]
        if td != "KHI_DOI_MUC_DICH" and thang(td) is None:
            b.x(f"{m}: tham_dinh_lai là YYYY-MM hoặc KHI_DOI_MUC_DICH")
        if td == "KHI_DOI_MUC_DICH" and cap != "CAP_1":
            b.x(f"{m}: {cap} cần tháng thẩm định lại cụ thể")
        if la_custodian(r["chu_so_huu"]):
            b.x(f"{m}: chu_so_huu là bên kỹ thuật")
        if re.search(r"rủi ro|kiểm toán|kiểm định", r["chu_so_huu"], re.I):
            b.w(f"{m}: chủ hệ thống “{r['chu_so_huu']}” thuộc tuyến 2 hoặc 3: ai sẽ thách thức hệ thống này?")
        print(f"  {m} {h.get('he_thong', '')[:34]:<34} {cap:<6} {r['trang_thai']:<13} duyệt: {r['nguoi_phe_duyet']}")
    print("\n  Theo cấp: " + ", ".join(f"{k} {v}" for k, v in sorted(dem.items())))
    p = GOC / "capstone/khung-ai/chinh-sach-ai.md"
    if not p.is_file():
        b.x("thiếu capstone/khung-ai/chinh-sach-ai.md")
    else:
        s = p.read_text(encoding="utf-8")
        for k in MUC_CS:
            d = muc(s, k)
            if d is None:
                b.x(f"chinh-sach-ai.md: thiếu mục '## {k}'")
            elif trong(d) or "<...>" in d:
                b.x(f"chinh-sach-ai.md: mục '{k}' còn chỗ chưa điền")
        d6 = muc(s, "6. Sử dụng bị cấm") or ""
        n = sum(1 for d in d6.splitlines() if d.strip().startswith(("-", "*", "1", "2", "3", "4", "5")))
        if d6 and n < 3:
            b.x("chinh-sach-ai.md: mục 6 cần ít nhất 3 sử dụng bị cấm")
    return b.ket("sổ đăng ký và chính sách AI")


if __name__ == "__main__":
    sys.exit(main())
