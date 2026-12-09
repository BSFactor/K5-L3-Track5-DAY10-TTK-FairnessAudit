#!/usr/bin/env python3
"""Checkpoint 2: soát phiếu tự kiểm capstone/checkpoint-2.md.

Mỗi phần có đường dẫn bằng chứng và một câu tự đánh giá; bảng soát chéo DriverFast (A10) điền đủ, cột Khớp là CO hoặc KHONG;
chủ hệ thống A10 giống nhau ở danh mục, sổ đăng ký và model card.
Cách dùng: python3 scripts/kiem_checkpoint2.py"""
import re
import sys

from _chung import GOC, Bao, doc, dong_gach, muc, trong, utf8


def bang(doan):
    out = []
    for d in (doan or "").splitlines():
        if not d.strip().startswith("|"):
            continue
        o = [x.strip() for x in d.strip().strip("|").split("|")]
        if set("".join(o)) <= set("-: ") or o[0] in ("Phần", "Thông tin"):
            continue
        out.append(o)
    return out


def main():
    utf8()
    b = Bao()
    p = GOC / "capstone/checkpoint-2.md"
    if not p.is_file():
        print("✗ thiếu capstone/checkpoint-2.md"); return 1
    s = p.read_text(encoding="utf-8")
    if re.search(r"^# .*Nhóm …", s, re.M):
        b.x("ghi tên nhóm ở dòng tiêu đề")
    dau = s.split("\n## ", 1)[0]
    phan = bang(dau)
    if len(phan) < 7:
        b.x("bảng bằng chứng phải đủ 7 dòng")
    for o in phan:
        if len(o) < 3:
            b.x(f"dòng “{o[0]}”: thiếu cột"); continue
        if trong(o[1]):
            b.x(f"{o[0]}: chưa ghi đường dẫn bằng chứng")
        else:
            for duong in re.split(r"[,;]\s*", o[1]):
                duong = duong.strip().strip("`")
                if duong and "/" in duong and not duong.lower().startswith(("fork", "http")) and "ngày" not in duong.lower() \
                        and not (GOC / duong).exists():
                    b.w(f"{o[0]}: không thấy {duong} trong fork này (nếu ở fork khác, ghi rõ fork Ngày nào)")
        if trong(o[2]):
            b.x(f"{o[0]}: chưa có câu tự đánh giá")
    sc = bang(muc(s, "Soát chéo DriverFast (A10)"))
    if len(sc) < 3:
        b.x("bảng soát chéo A10 cần đủ 3 dòng")
    for o in sc:
        if any(trong(x) for x in o):
            b.x(f"soát chéo “{o[0]}”: còn ô chưa điền"); continue
        if o[-1] not in ("CO", "KHONG"):
            b.x(f"soát chéo “{o[0]}”: cột Khớp phải là CO hoặc KHONG")
        elif o[-1] == "KHONG":
            b.w(f"soát chéo “{o[0]}”: chưa khớp; sửa trước khi nộp hoặc giải thích trong Điểm yếu nhất")
    if trong(muc(s, "Điểm yếu nhất nhóm tự thấy")):
        b.x("chưa ghi điểm yếu nhất nhóm tự thấy")
    # Đối chiếu chủ hệ thống A10 giữa các file
    chu = {}
    for ten, rel, cot in (("danh-muc-ai.csv", "capstone/khung-ai/danh-muc-ai.csv", "owner"),
                          ("so-dang-ky-ai.csv", "capstone/khung-ai/so-dang-ky-ai.csv", "chu_so_huu")):
        try:
            r = next((x for x in doc(rel) if x.get("ma") == "A10"), None)
        except (OSError, KeyError):
            r = None
        if r:
            chu[ten] = r.get(cot, "")
    try:
        mc = (GOC / "capstone/khung-ai/model-card.md").read_text(encoding="utf-8")
        chu["model-card.md"] = dong_gach(muc(mc, "1. Chi tiết mô hình"), "Chủ hệ thống (chức danh nghiệp vụ)")
    except OSError:
        pass
    gt = {k: v for k, v in chu.items() if not trong(v)}
    if len(set(x.lower() for x in gt.values())) > 1:
        b.w("chủ hệ thống A10 khác nhau giữa " + "; ".join(f"{k}: {v}" for k, v in gt.items()))
    return b.ket("checkpoint-2.md")


if __name__ == "__main__":
    sys.exit(main())
