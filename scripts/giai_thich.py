#!/usr/bin/env python3
"""Giải thích một phiên bản DriverFast: toàn cục (đặc trưng nào nặng nhất) và cục bộ (vì sao một hồ sơ bị từ chối).

Cách dùng: python3 scripts/giai_thich.py --ten v1 [--ho-so H00917]
Đóng góp tính trên thang log-odds so với một hồ sơ trung bình: với mô hình tuyến tính, đây chính là giá trị SHAP.
Phản thực (counterfactual): thay đổi nhỏ nhất ở một đặc trưng ứng viên tự cải thiện được để kết quả đổi thành duyệt."""
import argparse

from _mo_hinh import TEN_DE_DOC, doc_ho_so, doc_ket_qua, dong_gop, diem, nguong_cho, utf8

THAY_DUOC = [("diem_bai_test", range(1, 31), lambda r, k: dict(r, diem_bai_test=str(min(100, int(r["diem_bai_test"]) + k))), "điểm bài kiểm tra cao hơn {k} điểm"),
             ("so_vi_pham", range(1, 7), lambda r, k: dict(r, so_vi_pham=str(max(0, int(r["so_vi_pham"]) - k))), "ít hơn {k} lần vi phạm"),
             ("nam_kinh_nghiem", range(1, 11), lambda r, k: dict(r, nam_kinh_nghiem=str((int(r["nam_kinh_nghiem"]) if r["nam_kinh_nghiem"] else 0) + k)), "thêm {k} năm kinh nghiệm được khai")]


def thanh(v, rong=24):
    n = min(rong, int(round(abs(v) * 12)))
    return ("+" if v > 0 else "−") * max(1, n) if abs(v) >= 0.02 else "·"


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--ten", required=True)
    ap.add_argument("--ho-so")
    a = ap.parse_args()
    rows, mh = doc_ket_qua(a.ten)
    R = {r["ma_ho_so"]: r for r in doc_ho_so()}
    print(f"# Giải thích {a.ten}\n\n## Toàn cục: trung bình |đóng góp| trên 977 hồ sơ (log-odds)\n")
    tb = {}
    for r in R.values():
        for c, v in dong_gop(mh, r).items():
            tb[c] = tb.get(c, 0) + abs(v) / len(R)
    for c, v in sorted(tb.items(), key=lambda x: -x[1]):
        print(f"  {TEN_DE_DOC[c]:<28} {v:5.2f}  {thanh(v)}")
    if not a.ho_so:
        tu_choi = [r["ma_ho_so"] for r in rows if r["duyet"] == 0][:5]
        print(f"\nThêm --ho-so để giải thích một hồ sơ. Vài hồ sơ bị từ chối: {', '.join(tu_choi)}")
        return 0
    r = R.get(a.ho_so)
    if not r:
        raise SystemExit(f"✗ không có hồ sơ {a.ho_so}")
    d = diem(mh, r)
    ng = nguong_cho(r, mh["nguong"]) if mh.get("nguong") else 0.5
    print(f"\n## Cục bộ: {a.ho_so} · điểm {d:.2f} · ngưỡng {ng:.2f} · {'DUYỆT' if d >= ng else 'TỪ CHỐI'}\n")
    print("  " + ", ".join(f"{TEN_DE_DOC[c]}: {r[c] or 'trống'}" for c in mh["cot"]) + "\n")
    dg = dong_gop(mh, r)
    for c, v in sorted(dg.items(), key=lambda x: x[1]):
        print(f"  {TEN_DE_DOC[c]:<28} {v:+5.2f}  {thanh(v)}")
    if d < ng:
        print("\n## Phản thực: thay đổi nhỏ nhất ở một đặc trưng ứng viên tự cải thiện được\n")
        co = False
        for c, ks, f, mau in THAY_DUOC:
            if c not in mh["cot"]:
                continue
            for k in ks:
                r2 = f(r, k)
                if r2 == r:
                    break
                if diem(mh, r2) >= ng:
                    print(f"  Nếu {mau.format(k=k)}: điểm {diem(mh, r2):.2f}, được duyệt")
                    co = True
                    break
        if not co:
            print("  Không có thay đổi đơn lẻ nào trong phạm vi hợp lý làm kết quả đổi.")
        print("\nKhông đề xuất đổi giới tính, tuổi, nơi ở hay điện thoại: đó không phải việc ứng viên nên phải làm để được duyệt.")
    return 0


if __name__ == "__main__":
    main()
