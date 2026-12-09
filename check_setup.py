#!/usr/bin/env python3
"""Kiểm máy trước buổi Ngày 10: Python, các file của lab, chạy thử các script. In "Sẵn sàng" là xong."""
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass
G = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9 trở lên, máy đang có {sys.version.split()[0]}"); ok = False
else:
    print(f"✓ Python {sys.version.split()[0]}")
for f in ["du-lieu/ho-so-huan-luyen.csv", "du-lieu/dac-trung-de-xuat.csv", "du-lieu/hai-muoi-ung-vien.csv", "du-lieu/driverfast-v1.txt",
          "du-lieu/giai-thich-h01232.md", "du-lieu/tom-tat-cong-bang-giai-thich.md", "ngay-10/bien-dai-dien.csv", "ngay-10/tinh-tay.md",
          "ngay-10/thu-tu-choi.md", "ngay-10/dac-trung-v2.txt", "ngay-10/kiem-dinh.md", "capstone/khung-ai/model-card.md",
          "capstone/checkpoint-2.md"]:
    if not (G / f).exists():
        print(f"✗ Thiếu {f}"); ok = False
for s in ["kiem_bien_dai_dien.py", "kiem_tinh_tay.py", "kiem_thu_tu_choi.py", "kiem_kiem_dinh.py", "kiem_model_card.py",
          "kiem_checkpoint2.py", "kiem_so_dang_ky.py", "kiem_danh_gia.py"]:
    r = subprocess.run([sys.executable, "-X", "utf8", str(G / "scripts" / s)], cwd=G, capture_output=True, encoding="utf-8")
    if "Traceback" in (r.stdout + r.stderr):
        print(f"✗ scripts/{s} lỗi:\n{r.stderr[-400:]}"); ok = False
    else:
        print(f"✓ scripts/{s} chạy được")
r = subprocess.run([sys.executable, "-X", "utf8", str(G / "scripts" / "huan_luyen.py"), "--ten", "kiemtra", "--cau-hinh", "du-lieu/driverfast-v1.txt"],
                   cwd=G, capture_output=True, encoding="utf-8", timeout=120)
if r.returncode:
    print(f"✗ scripts/huan_luyen.py lỗi:\n{(r.stdout + r.stderr)[-400:]}"); ok = False
else:
    print("✓ scripts/huan_luyen.py huấn luyện thử được (khoảng 10 giây)")
for f in ("kiemtra-du-doan.csv", "kiemtra-mo-hinh.json"):
    try:
        (G / "ket-qua" / f).unlink()
    except OSError:
        pass
print("\nSẵn sàng" if ok else "\nChưa sẵn sàng: xem các dòng ✗ ở trên.")
sys.exit(0 if ok else 1)
