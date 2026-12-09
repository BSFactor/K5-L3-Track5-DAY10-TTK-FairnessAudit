# Handout 24 · Chu trình và Lab 10 từng bước

Mọi bài hôm nay là sửa một file trong `ngay-10/` rồi chạy một script. Mã viết hoa phải chép đúng. Nhiều giá trị trong một ô thì nối bằng `;`.
Đọc trước: `du-lieu/tom-tat-cong-bang-giai-thich.md`.

## Mã dùng chung

| Chỗ | Giá trị |
|---|---|
| `dai_dien_cho` | `GIOI_TINH` · `TUOI` (mang tín hiệu của thuộc tính đó) · `BAO_VE` (chính nó là căn cứ bị cấm phân biệt) · `KHONG` |
| `quyet_dinh` | `DUNG` · `BO` · `KIEM_DINH` (dùng nhưng phải đo công bằng trước khi duyệt) |
| Chỉ số chính | `DP` (chênh tỷ lệ duyệt) · `DI` (tỷ số tỷ lệ duyệt, bốn phần năm) · `EO` (chênh TPR) · `EODDS` (chênh TPR và FPR) · `PP` (chênh PPV) |
| Cách giảm thiểu | `BO_BIEN` · `TRONG_SO` · `NGUONG_NHOM` |
| Đề xuất | `DUYET` · `DUYET_CO_DIEU_KIEN` · `TRA_LAI` |

## Chu trình 1 · Biến đại diện (7 phút)
Mở `ngay-10/bien-dai-dien.csv`. Với mỗi đặc trưng F01–F10 trong `du-lieu/dac-trung-de-xuat.csv`: nó mang tín hiệu gì, dùng hay bỏ, một câu lý do.
Đọc cột Cramér’s V: trên 0,2 là đáng xem; gần 1 là gần như cùng một thông tin. Đọc cột liên quan công việc: không liên quan thì lý do gì để giữ?

```bash
python3 scripts/kiem_bien_dai_dien.py
```

## Chu trình 2 · Đo công bằng bằng tay (7 phút)
Mở `du-lieu/hai-muoi-ung-vien.csv`. Đếm theo nhóm, điền bảng trong `ngay-10/tinh-tay.md`, rồi trả lời hai câu: theo tỷ lệ duyệt thì sao, theo TPR thì sao.
Không dùng bảng tính: đếm trên giấy để thấy mỗi con số đến từ đâu.

```bash
python3 scripts/kiem_tinh_tay.py
```

## Chu trình 3 · Thư từ chối (7 phút)
Đọc `du-lieu/giai-thich-h01232.md`. Viết `ngay-10/thu-tu-choi.md` cho ứng viên: hai lý do, điều gì sẽ đổi kết quả. Lý do nào không viết được vào thư thì ghi vào dòng cho Ủy ban.

```bash
python3 scripts/kiem_thu_tu_choi.py
```

## Lab 10 · Kiểm định công bằng DriverFast (100 điểm)

Một bài, hai phần: Phần A (60 điểm, 50 phút trên lớp, sáu bước dưới đây) và Phần B (40 điểm, kiểm định nâng cao, nộp cùng hạn Checkpoint 2).

### Phần A (50 phút)

**Bước 1 · Mô hình gốc (6′).**

```bash
python3 scripts/huan_luyen.py --ten v1 --cau-hinh du-lieu/driverfast-v1.txt
python3 scripts/do_cong_bang.py --ten v1
```

Đọc `ket-qua/v1-cong-bang.md`. Điền mục 1 của `ngay-10/kiem-dinh.md`: độ chính xác, thuộc tính và chỉ số đáng lo nhất.

**Bước 2 · Chỉ số và ngưỡng (8′).** Mục 2, **trước** khi thử giảm thiểu. Hỏi: đây là quyết định gì? Nhãn đo điều gì? Ai chịu thiệt khi mô hình sai theo từng chiều?

**Bước 3 · Giảm thiểu (16′).** Chọn một hay nhiều cách:

```bash
# bỏ biến: sửa ngay-10/dac-trung-v2.txt rồi
python3 scripts/huan_luyen.py --ten v2 --cau-hinh ngay-10/dac-trung-v2.txt
# thêm cân lại trọng số theo một thuộc tính
python3 scripts/huan_luyen.py --ten v2 --cau-hinh ngay-10/dac-trung-v2.txt --trong-so gioi_tinh
# ngưỡng riêng cho một nhóm (hỏi Pháp chế trước khi đề xuất)
python3 scripts/huan_luyen.py --ten v2 --cau-hinh ngay-10/dac-trung-v2.txt --nguong khu_vuc:TINH_LAN_CAN=0.40
# rồi so sánh
python3 scripts/do_cong_bang.py --ten v2 --so-sanh v1
```

Thử nhiều lần thì đặt tên khác (`--ten thu1`); bản cuối cùng phải tên `v2`. Ghi mục 3, kể cả chỉ số xấu đi.

**Bước 4 · Giải thích (8′).** Lấy một hồ sơ có `duyet` là `0` trong `ket-qua/v2-du-doan.csv`.

```bash
python3 scripts/giai_thich.py --ten v2 --ho-so H00919
```

Mục 4: hai lý do bằng lời thường, điều gì sẽ đổi kết quả (lấy từ phần phản thực).

**Bước 5 · Model card và đề xuất (8′).** Điền mục 1–7 của `capstone/khung-ai/model-card.md` từ `ket-qua/v2-*`, rồi mục 5 của `kiem-dinh.md`.

```bash
python3 scripts/kiem_kiem_dinh.py
python3 scripts/kiem_model_card.py
```

**Bước 6 · Ghi chép và tự kiểm (4′).** `ngay-10/lab-10.md`, rồi `python3 -m labkit`.

### Phần B (~110 phút, nộp trước 23:59)

Xong Phần A thì bắt đầu ngay. Đề, báo cáo nhà cung cấp và tờ trả lời ở `ngay-10/lab-10-phan-b/`. Mục 0 (thẻ vai) điền trước khi chạy script.

```bash
python3 scripts/giao_thoa.py --ten v1 && python3 scripts/giao_thoa.py --ten v2
python3 scripts/rashomon.py --cau-hinh ngay-10/dac-trung-v2.txt
python3 scripts/khieu_nai.py --ten v1 && python3 scripts/khieu_nai.py --ten v2
python3 scripts/thieu_nhan_khau.py --ten v2
python3 scripts/kiem_dinh_llm.py
```

Mục 5: đọc `bao-cao-nha-cung-cap.md`, ghi số các đoạn có lỗi và lý do. Đẩy `tra-loi.md` cùng các file `ket-qua/` mới.

## Checkpoint 2 (35 phút)

1. Hoàn tất mục 8–10 của model card; mục 10 viết cho ứng viên.
2. Điền mục “Công bằng và minh bạch của mô hình” trong `capstone/van-hanh/charter-v0.md`.
3. Điền `capstone/checkpoint-2.md`: đường dẫn bằng chứng, một câu tự đánh giá mỗi phần, bảng soát chéo A10, điểm yếu nhất.
4. Cập nhật dòng A10 trong sổ đăng ký: `kiem_dinh_gan_nhat` là tháng hôm nay.
5. `python3 -m labkit --checkpoint-2`, đẩy lên fork.
