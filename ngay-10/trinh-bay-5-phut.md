# Dàn ý trình bày Checkpoint 2 · Tuấn · Nhóm TTK

> Dùng số từ kết quả v1/v2 hiện có, cập nhật ngày 2026-12-11. DI >= 0.80 khớp mục 2 báo cáo Phần A của Tùng. Chỉ tuyên bố Checkpoint 2 đủ bằng chứng sau khi hoàn thiện các phần còn lại và kiểm tra toàn gói.

## 0:00–0:45 · Quyết định đang kiểm định

Chúng tôi kiểm định DriverFast, công cụ hỗ trợ duyệt hồ sơ tài xế. Chủ hệ thống là Trưởng phòng Tuyển dụng tài xế; người tuyển dụng chịu trách nhiệm quyết định cuối. Dữ liệu gồm 977 hồ sơ giả lập. Nhãn là quyết định tuyển dụng cũ, chưa phải kết quả lái xe an toàn: đạt độ chính xác cao có thể chỉ là lặp lại cách tuyển cũ.

## 0:45–1:30 · Vì sao cần thay v1

V1 có độ chính xác 0.7083. DI theo khu vực là 0.47: tỷ lệ duyệt tỉnh lân cận khoảng 0.29 trên n=192, trong khi nội thành khoảng 0.60 trên n=427. Bỏ riêng cột giới tính không đủ vì biến đại diện và nhãn lịch sử vẫn có thể giữ thiên lệch. Tuấn đề xuất theo dõi DI vì nó không phụ thuộc nhãn cũ, nhưng vẫn phải công bố các chỉ số khác.

## 1:30–2:30 · V2 cải thiện gì, đánh đổi gì

Khánh đã chạy v2 với điểm kiểm tra, số vi phạm, kinh nghiệm và loại xe; bỏ giới tính, tuổi, hôn nhân, khu vực, thiết bị. Không dùng cân trọng số hay ngưỡng nhóm; ngưỡng duyệt chung là 0.50. DI giới đạt 0.91, tuổi 0.95, khu vực 0.99. Độ chính xác còn 0.6919, giảm khoảng 1.64 điểm phần trăm. Nhưng EO tuổi tăng từ 0.03 lên 0.16 và PP khu vực tăng từ 0.01 lên 0.21: chúng tôi không che chỉ số xấu đi. Nhóm từ 50 tuổi chỉ có n=40 nên kết luận cần dè dặt.

## 2:30–3:30 · Không bỏ qua nhóm giao thoa và dữ liệu thiếu

Nữ nội thành có n=55, tỷ lệ duyệt 0.42 và impact ratio 0.72. Khoảng tin cậy [0.45, 1.06] còn rộng: không đủ để khẳng định bất lợi chắc chắn, cũng không đủ để kết luận đạt. Ô nữ tỉnh lân cận chỉ n=19 bị loại khỏi tỷ số theo quy tắc script nhưng vẫn được công khai. Khi giấu 147 hồ sơ nhân khẩu học, DI trên phần còn biết khoảng 0.94, còn cận đầy đủ là [0.8159, 0.9990] dưới giả định biết đúng tổng số nữ. Không đoán giới tính từ tên để lấp phần thiếu.

## 3:30–4:15 · Minh bạch và kiểm định LLM

Model card nêu đầu vào, đánh đổi, giới hạn và quyền yêu cầu nhân viên xem xét lại. Kiểm định LLM từ phản hồi lưu sẵn cho thấy đổi danh tính và gọi lại đều làm lật 2/40 CV; ba cặp bất đồng theo giới đều bất lợi cho nữ ở lần gọi thứ nhất. Hai số tổng hợp bằng nhau chưa chứng minh có hoặc không có tác động của danh tính; cần đo lặp. Không thay công cụ hiện tại bằng LLM chỉ vì tỷ lệ nhóm nhìn đẹp.

## 4:15–5:00 · Kiến nghị và việc còn phải chốt

Kiến nghị là chỉ thử nghiệm có điều kiện, chưa triển khai từ chối tự động. Điều kiện trước triển khai: rà nhãn bằng kết quả năng lực có kiểm chứng; cho bổ sung kinh nghiệm thật; kiểm định độc lập cả giao thoa và độ bất định; công bố kênh khiếu nại có người xử lý. Đề xuất SLA nội bộ xác nhận trong 2 ngày làm việc và trả lời trong 5 ngày, không phải tuyên bố về thời hạn pháp luật. Báo cáo Phần A, model card, sổ đăng ký và bảng soát chéo đã đồng bộ; A10 vẫn chờ phê duyệt. Ủy ban quyết định cuối, người kiểm định chỉ ký báo cáo. A05/A08/A11 còn cảnh báo chưa kiểm định và cần theo lộ trình đã ghi.

## Các câu dễ được hỏi

- Vì sao không dùng độ chính xác làm kết luận công bằng? Vì nó đo khớp quyết định cũ, không đo trực tiếp năng lực hoặc cơ hội bình đẳng.
- Đạt DI có đủ không? Không; giao thoa nữ nội thành còn tỷ số 0.72 và các chỉ số dựa trên nhãn vẫn chênh.
- SHAP có giải thích nguyên nhân xã hội không? Không; đây là phân rã đóng góp của mô hình tuyến tính với giả định nhất định, không phải chứng minh nhân quả.
- Ai chịu trách nhiệm? Trưởng phòng Tuyển dụng tài xế là chủ nghiệp vụ, nhân viên quyết định cuối, nhóm Kiểm định phản biện độc lập và Ủy ban phê duyệt.
- Đã hoàn tất Checkpoint 2 chưa? Chỉ kết luận sau khi đủ bằng chứng và chạy kiểm tra toàn gói; model card đạt kiểm tra hình thức không đồng nghĩa toàn gói đạt.
