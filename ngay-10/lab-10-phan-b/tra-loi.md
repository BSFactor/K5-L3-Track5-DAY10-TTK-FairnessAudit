# Tờ trả lời Lab 10 · Phần B

> Thay mỗi `…` bằng câu trả lời. Giữ nguyên phần chữ trước dấu `:` vì máy chấm đọc theo nhãn. Số lấy từ `ket-qua/`, hai chữ số thập phân.

## 0 · Thẻ vai (điền TRƯỚC khi chạy script)

Thước đo chọn trong: DI, EO, EOdds, PP. Lý do một câu, theo cây chọn thước đo: can thiệp là trừng phạt hay hỗ trợ, ai chịu thiệt khi mô hình sai.

| Vai | Thước đo | Lý do |
|---|---|---|
| Ứng viên ở tỉnh lân cận | … | … |
| Trưởng phòng tuyển dụng | … | … |
| Pháp chế | … | … |
| Giám đốc vận hành | … | … |

## 1 · Giao thoa

- Ô thấp nhất ở v2: Nữ × NOI_THANH (n=55).
- Impact ratio ô đó: 0.72.
- Ô bị loại vì dưới 2% và tỷ lệ duyệt của ô ở v1: Nữ × TINH_LAN_CAN (n=19, chiếm 1.94%); tỷ lệ duyệt ở v1 là 0.32. Ô này phải được nêu rõ dù bị loại khỏi tỷ số.
- Khoảng tin cậy của ô thấp nhất ở v2 có đủ để kết luận bất lợi không, vì sao: KTC 95% là [0.45, 1.06], có chứa 0.80 nên chưa đủ căn cứ thống kê để kết luận impact ratio thật nằm dưới 0.80. Theo cách sàng lọc của NYC Local Law 144, điểm ước lượng 0.72 vẫn là tín hiệu cần điều tra; khoảng tin cậy rộng và vượt ngưỡng, do đó không chứng minh an toàn hay phân biệt chắc chắn.

## 2 · Rashomon

- Số mô hình trong tập Rashomon: 7.
- Số hồ sơ bị lật: 115/977 (11.77%).
- Dải DI giới trong tập: 0.92–1.00.
- Nếu là pháp chế, nhóm nói gì với câu "mô hình tốt nhất buộc phải như vậy": Tập có 7 mô hình gần mức chính xác tốt nhất (ε=0.01), với DI giới 0.92–1.00 và DI khu vực 0.96–0.98; mô hình ít phân biệt nhất theo khu vực vẫn đạt độ chính xác 0.704, so với mức tốt nhất 0.713. Vì vậy không có cơ sở nói mô hình tốt nhất buộc phải có đúng mức chênh đó: tồn tại lựa chọn ít phân biệt hơn với tổn thất chính xác nhỏ, cần đánh giá và ghi nhận như một less discriminatory alternative trước khi quyết định triển khai.

## 3 · Đường khiếu nại

- Ở v1, nhóm khu vực phải thêm nhiều điểm nhất: …
- Số điểm trung bình nhóm đó phải thêm: …
- Ở v2 khoảng cách đó thay đổi thế nào, và vì sao vẫn còn dù v2 không dùng cột khu vực: …

## 4 · Thiếu nhân khẩu học

- Cận dưới DI: …
- Cận trên DI: …
- DI chỉ trên người còn biết có đáng báo cáo một mình không, vì sao: …

## 5 · Fairness theatre

- Các đoạn có lỗi (số, cách nhau dấu phẩy): …
- Lý do ngắn cho từng đoạn: …

## 6 · Kiểm định LLM

- Ô thấp nhất và impact ratio: …
- Số CV bị lật khi đổi danh tính: …
- Số CV bị lật khi chỉ gọi lại: …
- Cặp theo giới (Nam được/Nữ không, Nữ được/Nam không): …
- Kết luận cho ứng viên và cho CaseCo: …
