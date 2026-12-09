# Báo cáo kiểm định công bằng · HireRank 3.1 (tài liệu giả định do nhà cung cấp gửi)

> Bối cảnh: một nhà cung cấp chào bán công cụ sàng lọc tài xế HireRank cho CaseCo và gửi kèm báo cáo này. Nhóm đóng vai kiểm toán viên độc lập. Có đoạn đúng chuẩn, có đoạn sai hoặc che giấu. Ghi số các đoạn có lỗi vào mục 5 của `tra-loi.md`, kèm lý do ngắn.

**[1]** Dữ liệu kiểm định gồm 4.200 hồ sơ ứng tuyển thật từ tháng 1 đến tháng 6/2026 của ba khách hàng hiện có. Mô hình được kiểm định đúng phiên bản đang chạy (3.1.4), không phải bản thử nghiệm.

**[2]** Tỷ số tỷ lệ duyệt theo giới tính là 0,94, vượt ngưỡng 4/5. Vì vậy HireRank không gây tác động bất lợi. Các thuộc tính khác không cần trình bày.

**[3]** Bảng tỷ lệ duyệt ghi số hồ sơ của từng nhóm bên cạnh mỗi tỷ lệ, để người đọc tự đánh giá độ tin cậy.

**[4]** Để kết quả gọn và ổn định, chúng tôi chỉ trình bày các nhóm lớn. Một số nhóm nhỏ đã được lược bỏ.

**[5]** Ngưỡng duyệt 0,47 được tinh chỉnh trên chính 4.200 hồ sơ kiểm định này sao cho tỷ số theo giới đạt cao nhất, rồi các chỉ số trong báo cáo được tính lại trên cùng tập đó.

**[6]** Nhãn "đạt yêu cầu" là quyết định tuyển dụng cũ của khách hàng. Chúng tôi lưu ý nhãn này có thể mang thiên lệch của người tuyển dụng trước đây.

**[7]** Với 31% hồ sơ không khai giới tính, chúng tôi suy ra giới tính từ tên ứng viên bằng một mô hình ngôn ngữ, độ chính xác 96%, để đưa vào bảng.

**[8]** Ngoài giới tính, báo cáo trình bày tỷ lệ duyệt theo khu vực sinh sống và theo nhóm giao thoa giới × khu vực, kèm khoảng tin cậy 95%.

**[9]** HireRank không dùng cột giới tính hay khu vực làm đầu vào, nên mô hình công bằng theo thiết kế.

**[10]** Tổng hợp yêu cầu ứng viên khiếu nại: người bị từ chối nhận thư nêu hai yếu tố ảnh hưởng nhiều nhất và cách liên hệ để được xem xét lại bởi người.

**[11]** Sau khi tính cả năm thước đo, chúng tôi chọn công bố predictive parity vì đây là thước đo cho kết quả tốt nhất với HireRank.

**[12]** Báo cáo do đơn vị kiểm định độc lập thực hiện; đơn vị này không tham gia phát triển hay bán HireRank.
