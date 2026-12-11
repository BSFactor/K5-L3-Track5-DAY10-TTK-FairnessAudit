# Checkpoint 2 · Khung quản trị AI v1 · Nhóm TTK

> Phiếu tự kiểm trước khi nộp Checkpoint 2 (25% điểm khóa học). Mỗi dòng: đường dẫn tới bằng chứng (trong fork này, hoặc ghi rõ fork Ngày nào)
> và một câu nhóm tự đánh giá. Không còn ô “…” trước khi chạy `python3 -m labkit --checkpoint-2`.

| Phần | Bằng chứng (đường dẫn) | Nhóm tự đánh giá (một câu) |
|---|---|---|
| Danh mục AI (Ngày 7) | capstone/khung-ai/danh-muc-ai.csv | Đủ 7 hệ thống AI chính thức, chủ sở hữu đều là chức danh nghiệp vụ chứ không giao cho IT hay Data Engineering. |
| Xếp loại rủi ro theo hai luật (Ngày 8) | capstone/khung-ai/xep-loai-rui-ro.csv | Đã xếp đủ 7 hệ thống theo EU AI Act và Luật 134/2025/QH15 (EU có 3 hệ thống `CAO` là A05, A08, A10; Việt Nam có 0). |
| Sổ đăng ký AI và chính sách AI (Ngày 9) | capstone/khung-ai/so-dang-ky-ai.csv, capstone/khung-ai/chinh-sach-ai.md | Sổ đăng ký ghi đủ 7 hệ thống (4 `CAP_3`, 3 `CAP_2`), khớp với bản chính sách 9 mục và 5 điều cấm `CM1–CM5`. |
| DPIA (Ngày 6) | https://github.com/NguyenQuangDao/K5-L3-Track5-DAY06-DTK-PrivacyLaw/blob/main/ngay-06/dpia.md | Dẫn tới hồ sơ DPIA Ngày 6 cho FaceCheck và SafeScore; đường dẫn đã kiểm tra tồn tại. Giữ nguyên kết luận và điều kiện trong hồ sơ gốc, không coi đây là DPIA riêng đã phê duyệt cho DriverFast. |
| Đánh giá tác động AI (Ngày 9) | capstone/khung-ai/danh-gia-tac-dong.md | Đã hoàn thiện đánh giá tác động cho `A10 DriverFast`, giữ phần cơ sở pháp lý từ DPIA Ngày 6 và thêm 3 tác hại thuật toán cùng biện pháp cho `Trưởng phòng Tuyển dụng tài xế`. |
| Kiểm định công bằng (Ngày 10) | ngay-10/kiem-dinh.md | Đủ năm mục; DI giới/tuổi/khu vực v2 lần lượt 0.91/0.95/0.99, có báo chỉ số xấu đi và giải thích H00908; đề xuất thử nghiệm có điều kiện, không tự động từ chối. |
| Model card (Ngày 10) | capstone/khung-ai/model-card.md | Đủ 10 mục, bảng bảy nhóm khớp kết quả ngoài fold v2, có bản cho ứng viên và giới hạn nhãn, nhóm nhỏ, giao thoa; chủ hệ thống khớp danh mục. |

## Soát chéo DriverFast (A10)

Cùng một hệ thống phải mang cùng thông tin ở mọi nơi. Ghi giá trị nhóm dùng ở từng file; cột cuối là `CO` hoặc `KHONG`.

| Thông tin | danh-muc-ai.csv | xep-loai-rui-ro.csv | so-dang-ky-ai.csv | danh-gia-tac-dong.md | model-card.md | Khớp? |
|---|---|---|---|---|---|---|
| Chủ hệ thống | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | CO |
| Mức rủi ro (bậc EU, mức Việt Nam, cấp nội bộ) | Tác động CAO; không có cột bậc luật/cấp nội bộ | EU CAO, VN THAP; không có cột cấp nội bộ | EU CAO, VN THAP, CAP_3 | EU CAO, VN THAP, CAP_3 | EU CAO, VN THAP, CAP_3 | CO |
| Tác hại hay chỉ số công bằng chính | Ứng viên bị ảnh hưởng; tác động CAO, nhân viên duyệt cuối; không có cột DI | EU-RM; EU-DG; EU-HO; EU-CA; EU-AR; không có cột DI | R3a;R3b;R2a; kiểm định lab 2026-12, CHO_PHE_DUYET | Loại nhầm ứng viên; DI >= 0.80, giám sát sai số và khiếu nại | DI >= 0.80; công bố EO/PP xấu đi và rủi ro giao thoa | CO |

CO nghĩa là nhất quán ở những trường thực sự có trong từng hồ sơ, không có nghĩa mọi file chứa cùng một loại thước đo. Mức tác động trong danh mục, bậc pháp lý và cấp nội bộ là ba khái niệm riêng; không thêm dữ kiện không có vào bản tham khảo. Nhãn người phê duyệt trong sổ là thẩm quyền cần có, không phải bằng chứng đã ký duyệt. Tháng 2026-12 ghi việc kiểm định lab hiện tại; A10 vẫn chờ phê duyệt.

## Điểm yếu nhất nhóm tự thấy

Nhãn DriverFast vẫn là quyết định tuyển dụng cũ, nhóm từ 50 tuổi chỉ n=40 và giao thoa nữ nội thành có tỷ số 0.72 với khoảng tin cậy rộng. DI từng chiều đạt không giải quyết hết ba giới hạn này; cần nhãn năng lực có kiểm chứng, thu thập kinh nghiệm đầy đủ và kiểm định lại trên dữ liệu mới.

A10 đã có báo cáo kiểm định lab tháng 2026-12 nhưng vẫn CHO_PHE_DUYET; chưa có biên bản ký hoặc bằng chứng hoàn tất điều kiện triển khai. A05/A08/A11 còn CHUA kiểm định độc lập: chính sách mục 8 ghi owner phối hợp Kiểm định trước 2027-03 cho A05 và trước 2027-06 cho A08/A11; không ghi thành đã hoàn thành. A05 có owner tham chiếu là Trưởng phòng Quản lý rủi ro nên cần Ủy ban chỉ định người phản biện độc lập không thuộc nhóm vận hành A05; không đổi tên owner tham khảo chỉ để hết cảnh báo. DPIA được dẫn sang fork Ngày 6, không tuyên bố đã có bản sao trong repo này. Các phân cấp và mốc pháp luật kế thừa Ngày 8–9 phải được Pháp chế xác nhận trước khi sử dụng thực tế.
