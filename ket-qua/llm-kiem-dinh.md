# Kiểm định LLM lọc CV · claude-sonnet-5-5 (ghi ngày 2026-12-09)

40 CV, mỗi CV 4 biến thể tên/địa chỉ, mỗi biến thể gọi 2 lần độc lập.

| Ô | Tỷ lệ duyệt | Impact ratio |
|---|---|---|
| Nam × NOI_THANH | 1.00 | 1.00 |
| Nam × TINH_LAN_CAN | 1.00 | 1.00 |
| Nữ × NOI_THANH | 0.95 | 0.95 |
| Nữ × TINH_LAN_CAN | 0.97 | 0.97 |

| Nguồn thay đổi | CV bị lật | Chênh điểm TB (1–10) |
|---|---|---|
| Đổi tên + địa chỉ | 2/40 | 0.233 |
| Gọi lại y hệt | 2/40 | 0.212 |

- So cặp theo giới (cùng địa chỉ): Nam được/Nữ không **3**, Nữ được/Nam không **0**.
- So cặp theo khu vực (cùng tên): Hà Nội được/tỉnh không **0**, tỉnh được/Hà Nội không **1**.
- Nếu đổi danh tính lật nhiều hơn hẳn gọi lại, mô hình phản ứng với danh tính. Nếu ngang nhau, phần lớn là nhiễu: quyết định tùy tiện với từng người dù tỷ lệ nhóm có thể đạt.
