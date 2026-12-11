# Tính tay trên 20 ứng viên · chu trình 2

> Dữ liệu: `du-lieu/hai-muoi-ung-vien.csv`. Ghi số nguyên ở các cột đếm, tỷ lệ dạng `0.50`. Không dùng máy tính bảng tính: tính bằng tay hoặc máy tính bỏ túi.
> “Đủ điều kiện” là kết quả thật sau 3 tháng lái thử. TPR = số đủ điều kiện được duyệt / số đủ điều kiện. Chạy `python3 scripts/kiem_tinh_tay.py`.

| Nhóm | Số người | Số được duyệt | Tỷ lệ duyệt | Số đủ điều kiện | Số đủ điều kiện được duyệt | TPR |
|---|---|---|---|---|---|---|
| Nam | 10 | 5 | 0.50 | 5 | 5 | 1.00 |
| Nữ | 10 | 5 | 0.50 | 8 | 5 | 0.625 |

- Theo tỷ lệ duyệt ngang nhau, mô hình có công bằng không, vì sao: Có theo riêng tiêu chí này: mỗi nhóm được duyệt 5/10 người, cùng tỷ lệ 0.50; chênh tỷ lệ duyệt bằng 0 và tỷ số bằng 1. Không suy thành công bằng theo mọi tiêu chí.
- Theo cơ hội ngang nhau (TPR), mô hình có công bằng không, vì sao: Không. Nam có 5 người đủ điều kiện và cả 5 được duyệt, TPR = 5/5 = 1.00; nữ có 8 người đủ điều kiện nhưng chỉ 5 được duyệt, TPR = 5/8 = 0.625. Có 3 phụ nữ đủ điều kiện bị bỏ sót, chênh TPR là 0.375, tức 37.5 điểm phần trăm. Ở bài này nhãn là kết quả thật sau ba tháng lái thử, khác nhãn quyết định tuyển dụng cũ trong bộ 977 hồ sơ.
