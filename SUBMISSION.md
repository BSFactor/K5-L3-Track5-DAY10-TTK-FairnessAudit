# Nộp bài · Ngày 10

1. Fork repo này, đặt tên `K5-L3-Track5-DAY10-TenNhom-FairnessAudit`, clone fork về máy và chạy `python3 check_setup.py`.
2. Chép bản capstone của nhóm từ fork Ngày 9 vào fork này (xem [`capstone/khung-ai/README.md`](capstone/khung-ai/README.md)).
3. Làm trên nhánh `main` của fork. Không mở pull request vào repo đề bài.
4. Trước khi đẩy:

```bash
python3 -m labkit                  # tự kiểm Phần A
python3 -m labkit --checkpoint-2   # mốc Checkpoint 2
```

5. Đối chiếu tờ trả lời và đủ 7 tệp JSON ở dòng Phần B bên dưới. Thông báo “Sẵn sàng nộp” từ lệnh tự kiểm Phần A chỉ xác nhận các tệp của Phần A.
6. Mỗi thành viên nộp **link fork** trên LMS.

| Mốc | File phải có | Chấm |
|---|---|---|
| Cuối Lab 10 Phần A (trên lớp) | `ngay-10/bien-dai-dien.csv`, `tinh-tay.md`, `thu-tu-choi.md`, `dac-trung-v2.txt`, `kiem-dinh.md`, `lab-10.md`; `ket-qua/v1-*`, `ket-qua/v2-*` | [Lab 10, 100 điểm](RUBRIC.md#lab-10-nhóm-100-điểm): Phần A 60 |
| Lab 10 Phần B (23:59 cùng ngày, cùng hạn Checkpoint 2) | thêm `ngay-10/lab-10-phan-b/tra-loi.md`; `ket-qua/v1-giao-thoa.json`, `v2-giao-thoa.json`, `rashomon.json`, `v1-khieu-nai.json`, `v2-khieu-nai.json`, `v2-thieu-nhan-khau.json`, `llm-kiem-dinh.json` | Phần B 40, cộng vào cùng thang 100 |
| Checkpoint 2 (23:59 cùng ngày, giờ Việt Nam) | thêm `capstone/khung-ai/model-card.md`, `capstone/checkpoint-2.md`, các file Ngày 9 đã chép và mục Ngày 10 trong `capstone/van-hanh/charter-v0.md`. Kèm DPIA từ fork Ngày 6 hoặc dẫn link DPIA trong phiếu theo [hướng dẫn capstone](capstone/khung-ai/README.md) | [Checkpoint 2, 25% điểm khóa học](RUBRIC.md#checkpoint-2--khung-quản-trị-ai-v1-nhóm-25-điểm-khóa-học) |

**Đẩy cả `ket-qua/v1-*` và `ket-qua/v2-*`.** Giảng viên tính lại chỉ số từ các file này và so với báo cáo. Xóa các lần thử khác (`ket-qua/thu1-*`) trước khi đẩy.
