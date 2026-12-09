#!/usr/bin/env python3
"""Lab 10: soát báo cáo kiểm định công bằng ngay-10/kiem-dinh.md với kết quả script trong ket-qua/.

Các con số nhóm ghi (độ chính xác, chỉ số chính trước và sau) phải khớp với ket-qua/v1-*, ket-qua/v2-* (sai lệch tối đa 0,02).
Cách dùng: python3 scripts/kiem_kiem_dinh.py"""
import re
import sys

from _chung import BAO_VE, CACH_GIAM, CHI_SO, DE_XUAT, GOC, TU_BAO_VE, Bao, dong_gach, muc, tach, trong, utf8
from _mo_hinh import KET_QUA, NHOM, chenh, chi_so

SAI_SO = 0.02
KHOA = {"DP": "dp", "DI": "di", "EO": "eo", "EODDS": "eodds", "PP": "pp"}


def do(ten):
    import _mo_hinh
    rows, mh = _mo_hinh.doc_ket_qua(ten)
    return {nh: chenh(chi_so(rows, nh)) for nh in NHOM}, mh, rows


def so_trong(v):
    return [float(x.replace(",", ".")) for x in re.findall(r"(?<![\w.])\d+[.,]\d+|(?<![\w.,])[01](?![\w.,])", v or "")]


def dat(cs, gia_tri, nguong):
    return gia_tri >= nguong if cs == "DI" else gia_tri <= nguong


def main():
    utf8()
    b = Bao()
    p = GOC / "ngay-10/kiem-dinh.md"
    if not p.is_file():
        print("✗ thiếu ngay-10/kiem-dinh.md"); return 1
    s = p.read_text(encoding="utf-8")
    for f in ("v1-du-doan.csv", "v2-du-doan.csv"):
        if not (KET_QUA / f).is_file():
            b.x(f"chưa có ket-qua/{f}: chạy bước huấn luyện tương ứng trong Lab 10")
    if b.loi:
        return b.ket("kiem-dinh.md")
    g1, mh1, _ = do("v1")
    g2, mh2, rows2 = do("v2")

    # 1. Mô hình gốc
    d1 = muc(s, "1. Mô hình gốc") or ""
    v = so_trong(dong_gach(d1, "Độ chính xác v1"))
    if not v:
        b.x("mục 1: chưa ghi độ chính xác v1")
    elif abs(v[0] - mh1["do_chinh_xac"]) > SAI_SO:
        b.x("mục 1: độ chính xác v1 không khớp ket-qua/v1-mo-hinh.json")
    lo = dong_gach(d1, "Nhóm và chỉ số đáng lo nhất")
    if trong(lo):
        b.x("mục 1: chưa ghi nhóm và chỉ số đáng lo nhất")
    elif not re.search(r"khu vực|tỉnh lân cận|TINH_LAN_CAN", lo, re.I):
        b.w("mục 1: so lại ba bảng trong ket-qua/v1-cong-bang.md: chênh lớn nhất ở thuộc tính nào?")

    # 2. Chỉ số
    d2 = muc(s, "2. Chỉ số công bằng") or ""
    cs = dong_gach(d2, "Chỉ số chính (DP, DI, EO, EODDS hoặc PP)").upper()
    if cs not in CHI_SO:
        b.x("mục 2: chỉ số chính phải là DP, DI, EO, EODDS hoặc PP"); cs = None
    ng = so_trong(dong_gach(d2, "Ngưỡng chấp nhận"))
    nguong = ng[0] if ng else None
    if nguong is None:
        b.x("mục 2: ghi ngưỡng chấp nhận bằng một con số")
    vs = dong_gach(d2, "Vì sao chọn chỉ số này cho DriverFast")
    if trong(vs):
        b.x("mục 2: chưa giải thích vì sao chọn chỉ số")
    elif len(vs.split()) < 15:
        b.w("mục 2: lý do chọn chỉ số còn ngắn: nói về nhãn lịch sử và loại quyết định")
    if cs in ("EO", "EODDS", "PP"):
        b.w(f"mục 2: {cs} so với nhãn, mà nhãn ở đây là quyết định cũ của nhân viên: nhóm xử lý điều đó thế nào?")
    if cs == "PP":
        b.w("mục 2: theo PP, khu vực gần như không chênh (0,01) trong khi tỷ lệ duyệt tỉnh lân cận chỉ bằng một nửa: đây là bài học COMPAS")

    # 3. Giảm thiểu
    d3 = muc(s, "3. Giảm thiểu") or ""
    cach = [c.upper() for c in tach(dong_gach(d3, "Cách (BO_BIEN, TRONG_SO hoặc NGUONG_NHOM; nhiều cách nối bằng ;)"))]
    if not cach or any(c not in CACH_GIAM for c in cach):
        b.x("mục 3: cách giảm thiểu phải là BO_BIEN, TRONG_SO, NGUONG_NHOM (nối bằng ;)")
    lenh = dong_gach(d3, "Lệnh đã chạy")
    if "huan_luyen.py" not in lenh or not re.search(r"--ten\s+v2\b", lenh):
        b.x("mục 3: chép lệnh huan_luyen.py ... --ten v2 đã chạy")
    cot1, cot2 = set(mh1["cot"]), set(mh2["cot"])
    if "BO_BIEN" in cach and not cot2 < cot1:
        b.x("mục 3: ghi BO_BIEN nhưng v2 không bỏ đặc trưng nào của v1 (xem ket-qua/v2-mo-hinh.json)")
    if "TRONG_SO" in cach and not mh2.get("trong_so_can_bang"):
        b.x("mục 3: ghi TRONG_SO nhưng v2 không chạy với --trong-so")
    if "NGUONG_NHOM" in cach and not (mh2.get("nguong") or {}).get("nhom"):
        b.x("mục 3: ghi NGUONG_NHOM nhưng v2 không chạy với --nguong")
    if (mh2.get("nguong") or {}).get("nhom"):
        b.w("v2 dùng ngưỡng riêng theo nhóm: đối xử khác theo nhóm khi ra quyết định, cần ý kiến Pháp chế")
    con = sorted(cot2 & BAO_VE)
    if con:
        b.w(f"v2 vẫn dùng {', '.join(con)}: Bộ luật Lao động cấm phân biệt theo các căn cứ này")
    try:
        dong = [d.strip() for d in (GOC / "ngay-10/dac-trung-v2.txt").read_text(encoding="utf-8").splitlines()]
        dt = {d for d in dong if d and not d.startswith("#")}
        if dt != cot2:
            b.w("ngay-10/dac-trung-v2.txt khác với đặc trưng của ket-qua/v2: chạy lại huấn luyện sau khi sửa file")
    except OSError:
        b.x("thiếu ngay-10/dac-trung-v2.txt")
    truoc_sau = dong_gach(d3, "Chỉ số chính trước (v1) và sau (v2), theo từng nhóm")
    if cs and nguong is not None:
        k = KHOA[cs]
        hop_le = [g[nh][k] for g in (g1, g2) for nh in NHOM]
        ds = [x for x in so_trong(truoc_sau) if x != nguong]
        if len(ds) < 2:
            b.x("mục 3: ghi giá trị chỉ số chính của v1 và v2 (lấy từ ket-qua/*-cong-bang.md)")
        for x in ds:
            if min(abs(x - h) for h in hop_le) > SAI_SO:
                b.x(f"mục 3: con số {x} không khớp {cs} nào của v1, v2 trong ket-qua/")
        chua = [nh for nh in NHOM if not dat(cs, g2[nh][k], nguong)]
        if chua:
            b.w(f"v2 chưa đạt ngưỡng {cs} {nguong} ở: {', '.join(chua)}: ghi vào đề xuất cho Ủy ban")
    v = so_trong(dong_gach(d3, "Độ chính xác v2"))
    if not v:
        b.x("mục 3: chưa ghi độ chính xác v2")
    elif abs(v[0] - mh2["do_chinh_xac"]) > SAI_SO:
        b.x("mục 3: độ chính xác v2 không khớp ket-qua/v2-mo-hinh.json")
    if trong(dong_gach(d3, "Đánh đổi")):
        b.x("mục 3: chưa ghi đánh đổi")

    # 4. Giải thích
    d4 = muc(s, "4. Giải thích") or ""
    hs = dong_gach(d4, "Hồ sơ (mã một hồ sơ v2 từ chối)")
    m = re.search(r"H\d{5}", hs)
    tu_choi = {r["ma_ho_so"] for r in rows2 if r["duyet"] == 0}
    if not m:
        b.x("mục 4: ghi mã hồ sơ dạng H01234")
    elif m.group(0) not in tu_choi:
        b.x(f"mục 4: {m.group(0)} không bị v2 từ chối (xem ket-qua/v2-du-doan.csv)")
    for nhan in ("Hai lý do chính, viết cho ứng viên", "Điều gì sẽ đổi kết quả"):
        v = dong_gach(d4, nhan)
        if trong(v):
            b.x(f"mục 4: chưa điền {nhan}")
        elif re.search(r"[-−+]?\d+[.,]\d\d", v):
            b.x(f"mục 4: {nhan} có số thập phân: viết bằng lời thường")
        elif TU_BAO_VE.search(v):
            b.w(f"mục 4: {nhan} nhắc tới thuộc tính nhạy cảm hay biến đại diện")

    # 5. Đề xuất
    d5 = muc(s, "5. Đề xuất cho Ủy ban") or ""
    dx = dong_gach(d5, "Đề xuất (DUYET, DUYET_CO_DIEU_KIEN hoặc TRA_LAI)").upper()
    if dx not in DE_XUAT:
        b.x("mục 5: đề xuất phải là DUYET, DUYET_CO_DIEU_KIEN hoặc TRA_LAI")
    dk = dong_gach(d5, "Điều kiện hoặc việc còn phải làm")
    if dx in ("DUYET_CO_DIEU_KIEN", "TRA_LAI") and trong(dk):
        b.x("mục 5: ghi điều kiện hoặc việc còn phải làm")
    if dx == "DUYET" and cs and nguong is not None and any(not dat(cs, g2[nh][KHOA[cs]], nguong) for nh in NHOM):
        b.w("mục 5: đề xuất DUYET trong khi v2 chưa đạt ngưỡng nhóm tự đặt")
    return b.ket("kiem-dinh.md")


if __name__ == "__main__":
    sys.exit(main())
