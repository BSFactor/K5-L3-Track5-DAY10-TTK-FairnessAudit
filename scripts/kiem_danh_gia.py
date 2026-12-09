#!/usr/bin/env python3
"""Đánh giá tác động của một hệ thống AI (capstone Ngày 9, soát lại ở Checkpoint 2).

Đọc capstone/khung-ai/danh-gia-tac-dong.md (đánh giá tác động của nhóm, Ngày 9), hoặc file được truyền vào.
Kiểm: đủ sáu mục, bảng tác hại có ít nhất 3 dòng với mức nghiêm trọng và khả năng từ 1 đến 3,
mỗi tác hại có biện pháp và người chịu trách nhiệm, có ghi phần dùng lại từ DPIA, đề xuất hợp lệ.
Cách dùng: python3 scripts/kiem_danh_gia.py [ĐƯỜNG_DẪN]"""
import re
import sys

from _chung import DE_XUAT_UB, GOC, Bao, la_custodian, muc, trong, utf8

MUC = ["1. Hệ thống và bối cảnh", "2. Dùng lại từ DPIA", "3. Tác hại", "4. Quyền và lợi ích bị chạm tới",
       "5. Biện pháp", "6. Rủi ro còn lại và đề xuất"]


def bang(doan):
    dong = [d for d in (doan or "").splitlines() if d.strip().startswith("|")]
    out = []
    for d in dong[2:]:
        o = [c.strip() for c in d.strip().strip("|").split("|")]
        if any(not trong(c) for c in o):
            out.append(o)
    return out


def main():
    utf8()
    b = Bao()
    rel = sys.argv[1] if len(sys.argv) > 1 else "capstone/khung-ai/danh-gia-tac-dong.md"
    p = GOC / rel
    if not p.is_file():
        print(f"✗ không thấy {rel}"); return 1
    s = p.read_text(encoding="utf-8")
    m = {k: muc(s, k) for k in MUC}
    for k, v in m.items():
        if v is None:
            b.x(f"thiếu mục '## {k}'")
        elif trong(v) or re.search(r"<\.\.\.>", v):
            b.x(f"mục '{k}' còn chỗ chưa điền")
    if b.loi:
        return b.ket(rel)
    th = bang(m["3. Tác hại"])
    if len(th) < 3:
        b.x(f"bảng tác hại mới có {len(th)} dòng; cần ít nhất 3")
    for i, o in enumerate(th, 1):
        if len(o) < 5:
            b.x(f"tác hại {i}: cần đủ 5 cột (tác hại, ai chịu, nghiêm trọng, khả năng, đảo ngược được)"); continue
        if o[2] not in ("1", "2", "3") or o[3] not in ("1", "2", "3"):
            b.x(f"tác hại {i}: mức nghiêm trọng và khả năng là 1, 2 hoặc 3")
        if o[4].upper() not in ("CO", "KHONG", "MOT_PHAN"):
            b.x(f"tác hại {i}: cột đảo ngược được là CO, KHONG hoặc MOT_PHAN")
    bp = bang(m["5. Biện pháp"])
    if len(bp) < len(th):
        b.w(f"có {len(th)} tác hại nhưng {len(bp)} biện pháp: tác hại nào chưa có biện pháp?")
    for i, o in enumerate(bp, 1):
        if len(o) >= 3 and la_custodian(o[2]):
            b.x(f"biện pháp {i}: người chịu trách nhiệm “{o[2]}” là bên kỹ thuật; ghi chức danh nghiệp vụ")
    if not re.search(r"DPIA|Ngày 6", m["2. Dùng lại từ DPIA"]):
        b.w("mục 2 chưa nói phần nào lấy từ DPIA Ngày 6")
    de = re.search(r"Đề xuất\s*:\s*([A-Z_]+)", m["6. Rủi ro còn lại và đề xuất"])
    if not de or de.group(1) not in DE_XUAT_UB:
        b.x(f"mục 6 cần dòng '- Đề xuất: ' với một trong {', '.join(sorted(DE_XUAT_UB))}")
    cao = [o for o in th if len(o) >= 5 and o[2] == "3" and o[4].upper() == "KHONG"]
    if cao and de and de.group(1) == "CHAP_NHAN":
        b.w("có tác hại nghiêm trọng mức 3 không đảo ngược được mà đề xuất chấp nhận không điều kiện")
    print(f"  {len(th)} tác hại, {len(bp)} biện pháp, đề xuất: {de.group(1) if de else '?'}")
    return b.ket(rel)


if __name__ == "__main__":
    sys.exit(main())
