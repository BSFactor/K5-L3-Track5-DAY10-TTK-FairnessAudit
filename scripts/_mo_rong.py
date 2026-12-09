"""Hàm dùng chung cho Lab 10 Phần B (kiểm định mở rộng). Chỉ thư viện chuẩn; mọi phép ngẫu nhiên đều cố định hạt giống để chấm lại được."""
import json
import random

from _mo_hinh import KET_QUA

HAT_GIONG = 10
SO_BOOTSTRAP = 1000


def ty_le(rows):
    return sum(r["duyet"] for r in rows) / len(rows) if rows else float("nan")


def bootstrap_ty_so(nhom, chuan, hat=HAT_GIONG, lan=SO_BOOTSTRAP):
    """Khoảng tin cậy 95% (phân vị) cho tỷ số tỷ lệ duyệt nhom/chuan, lấy mẫu lại có hoàn lại trong từng nhóm."""
    rd = random.Random(hat)
    a = [r["duyet"] for r in nhom]
    b = [r["duyet"] for r in chuan]
    ts = []
    for _ in range(lan):
        pa = sum(rd.choice(a) for _ in a) / len(a)
        pb = sum(rd.choice(b) for _ in b) / len(b)
        ts.append(pa / pb if pb else float("nan"))
    ts.sort()
    return ts[int(0.025 * lan)], ts[int(0.975 * lan) - 1]


def ghi(ten_file, du_lieu, md):
    KET_QUA.mkdir(exist_ok=True)
    (KET_QUA / f"{ten_file}.json").write_text(json.dumps(du_lieu, ensure_ascii=False, indent=1), encoding="utf-8")
    (KET_QUA / f"{ten_file}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    print(f"\nĐã ghi ket-qua/{ten_file}.json và .md")
