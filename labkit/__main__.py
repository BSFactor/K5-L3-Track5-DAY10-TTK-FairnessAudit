"""``python3 -m labkit [--capstone | --checkpoint-2] [ĐƯỜNG_DẪN]``: kiểm hình thức bài Lab 10 trước khi đẩy lên fork.

Chỉ soát hình thức: đủ file, giá trị hợp lệ, script chạy không lỗi, không còn ô "…". Nội dung đúng hay sai do giảng viên chấm."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


class KQ:
    def __init__(self):
        self.loi, self.canh_bao, self.dat = [], [], []


def chay(g: Path, script: str, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", str(g / "scripts" / script), *args],
                       cwd=g, capture_output=True, encoding="utf-8", timeout=60)
    return r.returncode, r.stdout + r.stderr


def dong_loi(out: str, n=3):
    ds = [d.strip() for d in out.splitlines() if d.strip().startswith("✗")]
    return "; ".join(d[2:] for d in ds[:n]) + (f"; … và {len(ds) - n} lỗi khác" if len(ds) > n else "")


def kiem_script(g, k, script, ten, ok_msg, *args):
    ma, out = chay(g, script, *args)
    if "Traceback" in out:
        k.loi.append(f"{ten}: script {script} lỗi khi chạy; chạy riêng để xem chi tiết")
    elif ma:
        k.loi.append(f"{ten}: {dong_loi(out) or 'chạy python3 scripts/' + script + ' để xem'}")
    else:
        k.dat.append(ok_msg)
    return out


def kiem_trong(g: Path, k: KQ, rel: str):
    p = g / rel
    if not p.is_file():
        k.loi.append(f"thiếu {rel}")
        return
    # Dòng trích dẫn (">") là hướng dẫn của mẫu, có thể nhắc tới "…"; không tính là ô trống.
    s = "\n".join(d for d in p.read_text(encoding="utf-8").splitlines() if not d.lstrip().startswith(">"))
    n = s.count("…") + len(re.findall(r"<\.\.\.>|Điền ở Ngày (?:[1-9]|10)\b", s))
    if n:
        k.loi.append(f"{rel}: còn {n} chỗ chưa điền (…, <...> hoặc 'Điền ở Ngày')")
    else:
        k.dat.append(f"{rel}: đã điền đủ")


def kiem_charter(g: Path, k: KQ, ten="Công bằng và minh bạch của mô hình"):
    p = g / "capstone/van-hanh/charter-v0.md"
    if not p.is_file():
        k.loi.append("thiếu capstone/van-hanh/charter-v0.md")
        return
    s = p.read_text(encoding="utf-8")
    a = s.find("## " + ten)
    if a < 0:
        k.loi.append(f"charter-v0.md thiếu mục '{ten}'")
        return
    b = s.find("\n## ", a + 3)
    doan = "\n".join(d for d in s[a:b if b > 0 else None].splitlines() if not d.lstrip().startswith(">"))
    if re.search(r"Điền ở Ngày|…|<\.\.\.>|<link ", doan):
        k.loi.append(f"charter-v0.md: mục '{ten}' chưa điền xong")
    else:
        k.dat.append(f"charter-v0.md: mục '{ten}' đã điền")


def canh_bao(k, out, nhan):
    for d in out.splitlines():
        if d.startswith("! "):
            k.canh_bao.append(f"{nhan}: " + d[2:])


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(prog="python3 -m labkit", description="Kiểm hình thức bài Lab Ngày 10 và Checkpoint 2.")
    ap.add_argument("path", nargs="?", default=".")
    nh = ap.add_mutually_exclusive_group()
    nh.add_argument("--capstone", action="store_true", help="kiểm thêm model card và mục Ngày 10 của Charter")
    nh.add_argument("--checkpoint-2", dest="cp2", action="store_true",
                    help="kiểm toàn bộ gói Checkpoint 2: sổ đăng ký, đánh giá tác động, model card, Charter, phiếu tự kiểm")
    a = ap.parse_args(argv)
    g = Path(a.path).resolve()
    k = KQ()
    try:
        if not a.cp2:
            out = kiem_script(g, k, "kiem_bien_dai_dien.py", "bien-dai-dien.csv", "bien-dai-dien.csv: đủ 10 đặc trưng, giá trị hợp lệ")
            canh_bao(k, out, "biến đại diện")
            kiem_script(g, k, "kiem_tinh_tay.py", "tinh-tay.md", "tinh-tay.md: bảng tính tay khớp dữ liệu")
            out = kiem_script(g, k, "kiem_thu_tu_choi.py", "thu-tu-choi.md", "thu-tu-choi.md: đủ, viết bằng lời thường")
            canh_bao(k, out, "thư từ chối")
            out = kiem_script(g, k, "kiem_kiem_dinh.py", "kiem-dinh.md", "kiem-dinh.md: đủ năm mục, số liệu khớp ket-qua/")
            canh_bao(k, out, "kiểm định")
            kiem_trong(g, k, "ngay-10/lab-10.md")
        if a.capstone or a.cp2:
            kiem_charter(g, k)
            out = kiem_script(g, k, "kiem_model_card.py", "model-card.md", "model-card.md: đủ mười mục, số liệu khớp ket-qua/v2")
            canh_bao(k, out, "model card")
        if a.cp2:
            kiem_charter(g, k, "Bộ máy quản trị AI")
            out = kiem_script(g, k, "kiem_so_dang_ky.py", "sổ đăng ký AI", "so-dang-ky-ai.csv và chinh-sach-ai.md: đủ, hợp lệ")
            canh_bao(k, out, "sổ đăng ký")
            kiem_script(g, k, "kiem_danh_gia.py", "danh-gia-tac-dong.md", "danh-gia-tac-dong.md: đủ sáu mục, ít nhất 3 tác hại")
            out = kiem_script(g, k, "kiem_checkpoint2.py", "checkpoint-2.md", "checkpoint-2.md: đủ bằng chứng, soát chéo A10")
            canh_bao(k, out, "Checkpoint 2")
    except (OSError, UnicodeError, subprocess.TimeoutExpired) as e:
        k.loi.append(f"Không chạy được bước kiểm tra: {e}")
    for s in k.dat:
        print("  ✓ " + s)
    for s in k.canh_bao:
        print("  ! " + s)
    for s in k.loi:
        print("  ✗ " + s)
    if k.loi:
        print(f"\nChưa đủ: {len(k.loi)} lỗi hình thức.")
        return 1
    print("\nSẵn sàng nộp" + (" Checkpoint 2." if a.cp2 else " cả phần capstone." if a.capstone else "."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
