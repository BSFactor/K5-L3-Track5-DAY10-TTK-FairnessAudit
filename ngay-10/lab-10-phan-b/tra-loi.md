# Tờ trả lời Lab 10 · Phần B

> Thay mỗi `…` bằng câu trả lời. Giữ nguyên phần chữ trước dấu `:` vì máy chấm đọc theo nhãn. Số lấy từ `ket-qua/`, hai chữ số thập phân.

## 0 · Thẻ vai (điền TRƯỚC khi chạy script)

Thước đo chọn trong: DI, EO, EOdds, PP. Lý do một câu, theo cây chọn thước đo: can thiệp là trừng phạt hay hỗ trợ, ai chịu thiệt khi mô hình sai.

Đề xuất của Tuấn, ghi trước khi chạy kiểm định LLM; cần cả nhóm xác nhận. Đây là các góc nhìn để thảo luận, không thay cho chỉ số chính ở Phần A.

| Vai | Thước đo | Lý do |
|---|---|---|
| Ứng viên ở tỉnh lân cận | DI | Tuyển dụng mở cơ hội việc làm; ứng viên muốn tỷ lệ được tiếp cận cơ hội không thấp hơn đáng kể chỉ vì thuộc một nhóm, nhất là khi nhãn cũ có thể thiên lệch. |
| Trưởng phòng tuyển dụng | EO | Muốn tránh bỏ sót người đủ năng lực khi tuyển dụng; cần nhãn năng lực đáng tin thay cho quyết định tuyển dụng cũ để diễn giải cơ hội ngang nhau. |
| Pháp chế | DI | Dùng tỷ số tỷ lệ duyệt để sàng lọc dấu hiệu bất lợi giữa các nhóm và giao thoa; vượt một ngưỡng thống kê không tự chứng minh tuân thủ pháp luật. |
| Giám đốc vận hành | EOdds | Cần xem cả người đủ năng lực bị loại và người chưa đủ năng lực được nhận vì hai loại sai sót ảnh hưởng tới sinh kế lẫn an toàn; nhãn lịch sử chưa đo trực tiếp năng lực đó. |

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

- Ở v1, nhóm khu vực phải thêm nhiều điểm nhất: TINH_LAN_CAN (132 hồ sơ bị mô hình toàn bộ từ chối).
- Số điểm trung bình nhóm đó phải thêm: 13.42 điểm; so với NGOAI_THANH 8.21 và NOI_THANH 8.33.
- Ở v2 khoảng cách đó thay đổi thế nào, và vì sao vẫn còn dù v2 không dùng cột khu vực: TINH_LAN_CAN còn 88 hồ sơ bị từ chối, phải thêm trung bình 9.94 điểm, giảm 3.48 điểm; NGOAI_THANH 9.16 (n=159 bị từ chối) và NOI_THANH 8.65 (n=191 bị từ chối). Chênh lớn nhất giữa ba nhóm giảm từ 5.21 xuống 1.29 điểm. Phân bố điểm kiểm tra, vi phạm, kinh nghiệm và cơ chế thiếu vẫn có thể khác theo khu vực nên bỏ cột không bảo đảm cùng gánh nặng. Các trung bình tính trên người có đường tăng điểm, với tập người bị từ chối thay đổi giữa hai bản, không phải tác động nhân quả trên cùng một nhóm cố định. Cả ba nhóm ở hai bản đều không có hồ sơ thuộc loại không thể đạt dù 100 điểm. Script dùng mô hình huấn luyện toàn bộ, khác đánh giá ngoài fold; việc thử khai 3 năm chỉ minh họa, không được hướng dẫn khai sai kinh nghiệm.

## 4 · Thiếu nhân khẩu học

- Cận dưới DI: 0.82 (giá trị chưa làm tròn 0.8159).
- Cận trên DI: 1.00 (giá trị chưa làm tròn 0.9990, không phải bằng nhau tuyệt đối).
- DI chỉ trên người còn biết có đáng báo cáo một mình không, vì sao: Không. Chỉ số trên phần còn biết là 0.94 nhưng đã giấu 147 hồ sơ (15%, trong đó tổng cộng 15 nữ); phải báo cả cận [0.82, 1.00] và giả định biết đúng tổng số nữ ở cấp tổng hợp. Cận dưới chưa làm tròn 0.8159 vượt tiêu chí đề xuất 0.80 trên dữ liệu và giả định này; điều đó không chứng minh mọi khía cạnh công bằng hay cơ chế thiếu trong thực tế. DI thật trong thí nghiệm là 0.91, nằm trong khoảng; không suy đoán giới tính từ tên hoặc ảnh để thay dữ liệu thiếu. Nguồn: ket-qua/v2-thieu-nhan-khau.json.

## 5 · Fairness theatre

- Các đoạn có lỗi (số, cách nhau dấu phẩy): 2, 4, 5, 7, 9, 11
- Lý do ngắn cho từng đoạn: [2] Một tỷ số theo giới đạt ngưỡng không loại trừ bất lợi theo thuộc tính khác hoặc nhóm giao thoa, cũng không chứng minh mọi quyết định công bằng. [4] Lược bỏ nhóm nhỏ mà không công khai số lượng, tỷ lệ và lý do làm che khuất bất lợi; cần báo chúng cùng độ bất định ngay cả khi loại khỏi phép tính tỷ số. [5] Tinh chỉnh ngưỡng và đánh giá trên cùng tập tạo đánh giá lạc quan; phải tách tập chọn ngưỡng và tập kiểm định độc lập. [7] Thay dữ liệu tự khai còn thiếu bằng giới tính suy từ tên tạo sai số đo lường và che độ bất định; độ chính xác tổng thể cao không bảo đảm đúng cho từng nhóm, nên cần công khai phần thiếu và phân tích cận thay thế. [9] Bỏ cột giới tính và khu vực không loại được biến đại diện, thiên lệch nhãn hay bất lợi ở đầu ra. [11] Chọn chỉ số đẹp nhất sau khi xem năm kết quả là chọn lọc báo cáo; phải chọn trước theo tác hại cần kiểm soát và công bố đánh đổi với các chỉ số còn lại. Các đoạn 1, 3, 6, 8, 10, 12 không có lỗi phương pháp rõ ràng từ nội dung đã cho.

## 6 · Kiểm định LLM

- Ô thấp nhất và impact ratio: Nữ × NOI_THANH, 0.95 (38/40 được duyệt); hai ô Nam cùng đạt 1.00.
- Số CV bị lật khi đổi danh tính: 2/40 CV, tương ứng 5.00%.
- Số CV bị lật khi chỉ gọi lại: 2/40 CV, tương ứng 5.00%; có 2/160 biến thể đổi quyết định giữa hai lần gọi, không nhầm mẫu số biến thể với mẫu số CV.
- Cặp theo giới (Nam được/Nữ không, Nữ được/Nam không): 3, 0 (so cùng CV và cùng địa chỉ ở lần gọi thứ nhất, tổng cộng 80 cặp).
- Kết luận cho ứng viên và cho CaseCo: Tỷ lệ nhóm cao không bảo đảm từng người được đánh giá ổn định: cùng hồ sơ vẫn có thể đổi kết quả khi đổi danh tính hoặc chỉ gọi lại. Hai cách so đều lật 2/40 CV nên chưa tách được ảnh hưởng danh tính khỏi nhiễu bằng số tổng hợp này; ba cặp bất đồng đều bất lợi cho nữ cần được kiểm tra thêm, không đủ để kết luận không có thiên lệch hoặc khẳng định quan hệ nhân quả. CaseCo cần người xem xét trước khi từ chối, kênh khiếu nại và kiểm định lặp với nhiều lượt gọi, nhiều CV cùng prompt được cố định. Kết quả được tính lại từ 320 phản hồi có sẵn trong du-lieu/llm-phan-hoi.jsonl; nhãn model claude-sonnet-5-5 và ngày 2026-12-09 là metadata của bộ dữ liệu, không phải lượt gọi API mới hay kiểm chứng độc lập nguồn gốc model.
