# Chính sách AI của CaseCo · bản phác thảo

> Một đến hai trang. Thay mọi “…” bằng nội dung của nhóm, mỗi mục vài gạch đầu dòng. Khung và câu hỏi của từng mục: `du-lieu/khung-chinh-sach-ai.md`.
> Bắt đầu từ ba mục cấm nhóm viết ở chu trình 2. Chạy `python3 scripts/kiem_so_dang_ky.py`.

## 1. Mục đích và phạm vi

- Chính sách này thiết lập quy tắc phân cấp rủi ro, thẩm quyền phê duyệt, yêu cầu bằng chứng và cơ chế giám sát trong suốt vòng đời hệ thống AI của CaseCo tại Việt Nam và khi cung cấp hoặc mở rộng dịch vụ sang thị trường EU (Berlin, Ba Lan).
- Phạm vi áp dụng bao trùm mọi hệ thống AI tự phát triển nội bộ (`DriverFast`, `SafeScore`, `BonusFit`, `Phát hiện cuốc xe gian lận`), hệ thống mua hoặc tích hợp mô hình/API của bên thứ ba (`FaceCheck`, `Chatbot hỗ trợ khách`, `TomTat`) và các công cụ AI bên ngoài do nhân viên sử dụng trong công việc chuyên môn.
- "Hệ thống AI" được hiểu theo Điều 3 EU AI Act và Luật Trí tuệ nhân tạo 134/2025/QH15 là hệ thống dựa trên máy vận hành với các mức độ tự chủ khác nhau, suy luận từ dữ liệu đầu vào để tạo dự báo, xếp hạng, nội dung, khuyến nghị hoặc quyết định ảnh hưởng tới môi trường thực hay số (không bao gồm quy tắc nghiệp vụ cố định không có suy luận mô hình như khóa tài khoản sau 5 lần sai mật khẩu `A04`).

## 2. Nguyên tắc

- **Công bằng và không phân biệt đối xử (`QUYEN_CON_NGUOI`):** Không đưa thuộc tính nhạy cảm được bảo vệ hoặc biến đại diện mạnh vào mô hình; mọi phiên bản mô hình ảnh hưởng nhân sự/thu nhập phải kiểm định trên tập thuộc tính giữ riêng đạt tỷ số duyệt/phân bổ ≥ 0,80 giữa các nhóm và Cramér's V < 0,20.
- **Minh bạch và khả năng giải thích (`MINH_BACH`):** 100% giao diện tương tác AI trực tiếp (`Chatbot hỗ trợ khách`) và nội dung do AI tổng hợp phải gắn thông báo nhận diện rõ ràng ngay đầu phiên (Điều 50 EU AI Act, Điều 11 Luật 134/2025); mọi quyết định bất lợi lên tài xế, ứng viên phải kèm lý do chính có thể hiểu được.
- **An toàn, chất lượng dữ liệu và quyền riêng tư (`AN_TOAN`):** 100% tập dữ liệu huấn luyện phải có datasheet được duyệt và lọc bỏ 100% bản ghi đã rút sự đồng ý hoặc phản đối xử lý theo Luật 91/2025/QH15 trước mỗi lần huấn luyện; thiết lập ngưỡng chặn trôi dạt và nút dừng khẩn cấp.
- **Trách nhiệm giải trình và giám sát của con người (`TRACH_NHIEM`):** Mọi hệ thống AI phải có một chủ sở hữu nghiệp vụ định danh; không hệ thống nào được tự động khóa tài khoản, cắt thưởng hay loại hồ sơ vĩnh viễn mà không có kênh con người có thẩm quyền xem xét lại và đảo quyết định trong vòng 24 giờ.

## 3. Vai trò

- **Cơ quan quản trị:** Hội đồng quản trị (`HDQT`) và Ủy ban Kiểm toán (`UB_KT`) phê duyệt khẩu vị rủi ro, nhận báo cáo hằng quý về danh mục hệ thống `CAP_3`, sự cố nghiêm trọng và kết quả kiểm toán độc lập.
- **Tuyến 1 (Sở hữu rủi ro):** Chủ hệ thống (`CHU_HT`) bắt buộc là giám đốc hoặc trưởng bộ phận nghiệp vụ sử dụng kết quả (như Giám đốc Vận hành tài xế, Trưởng phòng Tuyển dụng tài xế — không giao cho IT hay Nhóm Khoa học dữ liệu); Nhóm Khoa học dữ liệu (báo cáo `CTO`) xây dựng mô hình và chuẩn bị hồ sơ kỹ thuật, datasheet, model card.
- **Tuyến 2 (Giám sát và thách thức độc lập):** Phòng Rủi ro AI (`RR_AI`, báo cáo `CRO`) quản lý sổ đăng ký, sàng lọc tiếp nhận và phê duyệt `CAP_2`; Nhóm Kiểm định mô hình (`KD`, báo cáo `CRO`, độc lập hoàn toàn với `CTO`) kiểm định độc lập và ký báo cáo kiểm định nhưng không phê duyệt; Cán bộ bảo vệ dữ liệu cá nhân (`DPO`, báo cáo Giám đốc Pháp chế `GC`) đồng phê duyệt mọi hệ thống có dữ liệu cá nhân.
- **Ủy ban Quản trị AI (`UB_AI`):** Do `CRO` chủ trì cùng `GC`, `DPO`, `CTO`, `COO`, `CPO`, họp định kỳ hằng tháng và nối liên thông danh mục, chủ sở hữu, lịch họp với Hội đồng quản trị dữ liệu (Ngày 2) để phê duyệt chính sách AI và các hệ thống `CAP_3`.
- **Tuyến 3 (Đảm bảo độc lập):** Kiểm toán nội bộ báo cáo trực tiếp `UB_KT`, đánh giá độc lập hiệu lực vận hành của cả Tuyến 1 và Tuyến 2.

## 4. Phân cấp rủi ro

- **`CAM` (`R0`):** Khớp bất kỳ mục sử dụng bị cấm `CM1–CM5` tại Mục 6; từ chối ngay tại bước sàng lọc tiếp nhận và lưu vết để chặn tái nộp.
- **`CAP_3` — Cao (`R3a`, `R3b`, `R3c`):** Hệ thống thuộc bậc rủi ro cao theo EU AI Act hoặc Danh mục rủi ro cao tại QĐ 33/2026/QĐ-TTg của Luật 134/2025 (`R3a`), hoặc ra/hỗ trợ quyết định về việc làm, thu nhập, thưởng, khóa tài khoản, quyền dùng dịch vụ của một cá nhân cụ thể (`R3b`), hoặc xử lý dữ liệu sinh trắc học (`R3c`). Phân cấp nội bộ của CaseCo chặt hơn danh mục QĐ 33/2026 nên các hệ thống lao động/sinh trắc ở mức `THAP` tại Việt Nam (`DriverFast`, `SafeScore`, `Phát hiện cuốc xe gian lận`, `FaceCheck`) vẫn bắt buộc quản trị ở `CAP_3`.
- **`CAP_2` — Trung bình (`R2a`, `R2b`, `R2c`):** Không thuộc `CAP_3` nhưng có xử lý dữ liệu cá nhân (`R2a`), tương tác trực tiếp với khách hàng/tài xế hoặc hiển thị nội dung do AI tạo theo tiêu chí NĐ 142/2026 Điều 9 (`R2b`), hoặc sử dụng mô hình/dịch vụ AI của bên thứ ba (`R2c`).
- **`CAP_1` — Thấp (`R1`):** Hệ thống dùng dữ liệu gộp phi cá nhân cho vận hành nội bộ, không khớp bất kỳ quy tắc nào ở trên (ví dụ dự báo lượt sạc theo trạm `SacDien`).

## 5. Phê duyệt và bằng chứng

- **`CAM`:** `RR_AI` ghi nhận quyết định từ chối trên cơ sở phiếu tiếp nhận (`EV-HS`) và báo cáo `UB_AI`; không thẩm định lại (`KHONG`).
- **`CAP_1`:** `CHU_HT` phê duyệt và chịu trách nhiệm với bằng chứng tối thiểu gồm phiếu tiếp nhận (`EV-HS`) và bản tự đánh giá rủi ro (`EV-TDG`).
- **`CAP_2`:** `RR_AI` phê duyệt (cộng `DPO` đồng phê duyệt nếu khớp `R2a`), chủ hệ thống không tự duyệt; bằng chứng tối thiểu gồm `EV-HS`, `EV-TDG`, bổ sung `EV-DPIA` nếu có dữ liệu cá nhân (`R2a`), `EV-MB` nếu tương tác/sinh nội dung (`R2b`) và `EV-NCC` nếu dùng bên thứ ba (`R2c`).
- **`CAP_3`:** `UB_AI` phê duyệt sau khi `KD` ký báo cáo kiểm định độc lập (cộng `DPO` đồng phê duyệt nếu có dữ liệu cá nhân); bằng chứng tối thiểu bắt buộc gồm `EV-HS`, `EV-AIIA`, `EV-DS`, `EV-KD`, `EV-MC`, `EV-GS`, `EV-CN`, `EV-PC`, cộng `EV-DPIA` (nếu có dữ liệu cá nhân), `EV-CB` (kiểm định công bằng theo nhóm) và `EV-NCC` (nếu dùng bên thứ ba). Thiếu bằng chứng cốt lõi thì `UB_AI` trả lại hồ sơ (`TRA_LAI`), không duyệt nợ.

## 6. Sử dụng bị cấm

- **CM1 — Cấm suy luận cảm xúc, thái độ ở nơi làm việc:** Không dùng mô hình AI phân tích bản ghi âm giọng nói tổng đài (`GiongNoi`), hình ảnh khuôn mặt từ camera trong xe (`MoodCam`) hoặc dữ liệu sinh trắc để suy luận cảm xúc, mức bực bội/hài lòng của tài xế và nhân viên nhằm chấm KPI, tính thưởng hay ưu tiên điều phối cuốc (ngoại lệ duy nhất là phát hiện buồn ngủ, mất tập trung vì an toàn giao thông được `UB_AI` phê duyệt riêng); kiểm qua sàng lọc `R0`, danh sách biến đầu vào và kiểm toán hợp đồng API.
- **CM2 — Cấm dùng thuộc tính nhạy cảm và biến thay thế để ra quyết định về người:** Không đưa dân tộc, tôn giáo, quốc tịch, giới tính, tình trạng hôn nhân hoặc biến thay thế (quê quán, họ và tên đệm, dòng thiết bị điện thoại) vào mô hình tuyển dụng (`DriverFast`), chấm điểm an toàn (`SafeScore`), thưởng tuần (`BonusFit`), khóa tài khoản hay tín dụng (`PayLater`); kiểm qua datasheet, danh sách biến đặc trưng và báo cáo kiểm định công bằng độc lập của `KD`.
- **CM3 — Cấm chấm điểm từ hành vi ngoài nền tảng CaseCo:** Không thu thập hoặc dùng hoạt động mạng xã hội, danh bạ điện thoại hay hành vi ngoài ứng dụng để chấm điểm tín nhiệm nhằm từ chối khách đặt xe hoặc loại ứng viên tài xế; kiểm qua hồ sơ DPIA, luồng nạp dữ liệu và kiểm toán quyền truy cập ứng dụng di động.
- **CM4 — Cấm thu thập ảnh khuôn mặt không chọn lọc:** Không quét hoặc cào ảnh khuôn mặt từ internet, camera công cộng hay đưa ảnh khuôn mặt tài xế sang bất kỳ công cụ AI nào ngoài luồng xác minh 1:1 của `FaceCheck`; kiểm qua nhật ký lưu chuyển dữ liệu sinh trắc và rà soát của `DPO`.
- **CM5 — Cấm thao túng vượt ngưỡng an toàn:** Không dùng thuật toán thưởng động hay thông báo thúc ép ngầm để lôi kéo tài xế nhận thêm cuốc khi đã chạm trần giờ lái xe an toàn; kiểm qua chốt chặn cứng trong quy tắc nghiệp vụ của `BonusFit` và báo cáo giám sát sự cố an toàn hằng tháng.

## 7. Sổ đăng ký và tiếp nhận

- Mọi hệ thống AI phải nộp phiếu tiếp nhận cho Phòng Rủi ro AI và được ghi vào sổ đăng ký AI (`capstone/khung-ai/so-dang-ky-ai.csv`) trước khi khởi tạo phát triển, ký hợp đồng mua sắm hoặc triển khai lên môi trường thực tế; nghiêm cấm triển khai hệ thống AI ngoài sổ (Shadow AI).
- Sổ đăng ký bắt buộc duy trì đủ 12 trường cho từng hệ thống: `ma`, `he_thong`, `muc_dich`, `chu_so_huu`, `bac_eu`, `muc_vn`, `cap_noi_bo`, `quy_tac`, `nguoi_phe_duyet`, `trang_thai`, `kiem_dinh_gan_nhat` và `tham_dinh_lai`.
- Phòng Rủi ro AI là đơn vị giữ sổ, đối chiếu sổ đăng ký với nhật ký triển khai production và cổng chi phí đám mây/API định kỳ hằng quý để phát hiện kịp thời lệch phiên bản, đổi mục đích hoặc công cụ AI tự phát.

## 8. Giám sát, thẩm định lại, ngoại lệ

- **Chu kỳ giám sát và thẩm định lại:** Hệ thống `CAP_3` thẩm định lại định kỳ tối đa 12 tháng/lần, `CAP_2` tối đa 24 tháng/lần, `CAP_1` thẩm định lại khi đổi mục đích (`KHI_DOI_MUC_DICH`). Mọi hệ thống phải thẩm định lại ngay lập tức khi thay đổi mục đích sử dụng, đổi mô hình nền, mở rộng sang thị trường pháp lý mới (như Ba Lan) hoặc chỉ số trôi dạt/khiếu nại vượt ngưỡng cảnh báo.
- **Lộ trình bắt buộc cho hệ thống `CAP_3` hiện hữu chưa kiểm định độc lập:** Đối với các hệ thống `CAP_3` đã vận hành trước khi bộ máy kiểm định đi vào hoạt động (`A05` Phát hiện cuốc xe gian lận, `A08` SafeScore, `A10` DriverFast, `A11` FaceCheck đang ở trạng thái `CHUA` kiểm định độc lập), chủ hệ thống phải phối hợp `KD` hoàn tất hồ sơ bổ sung và kiểm định độc lập theo hai đợt: xong `A05` và `A10` chậm nhất tháng **2027-03**, xong `A08` và `A11` chậm nhất tháng **2027-06** (trước mọi kế hoạch mở rộng sang Ba Lan và trước hạn Phụ lục III EU `2027-12`). Hệ thống quá hạn chưa đạt kiểm định phải chuyển sang chế độ con người duyệt 100% hoặc `TAM_DUNG`.
- **Quản lý ngoại lệ:** Tuyệt đối không cấp ngoại lệ cho các sử dụng bị cấm (`CAM`). Mọi ngoại lệ tạm thời về tiến độ bằng chứng với `CAP_3` chỉ do `UB_AI` phê duyệt (với `CAP_2` do `CRO` và `GC` đồng ký), thời hạn tối đa 90 ngày kèm biện pháp kiểm soát bù đắp và ghi nhận vào sổ đăng ký; chủ hệ thống không có quyền tự ký chấp nhận rủi ro trên hệ thống của mình.

- **Cập nhật Ngày 10, tháng 2026-12:** A10 đã có kiểm định lab, model card và đề xuất có điều kiện; sổ ghi `CHO_PHE_DUYET`, không còn ghi `CHUA`. Kiểm định lab không thay thế chữ ký độc lập và biên bản phê duyệt. Lộ trình bổ sung bằng chứng A10 trước 2027-03 vẫn giữ. A05/A08/A11 vẫn chưa kiểm định; với A05, `UB_AI` phải chỉ định người phản biện độc lập với chủ hệ thống thuộc Phòng Quản lý rủi ro, không cho cùng người vận hành tự xác nhận kết quả kiểm định.

## 9. Chủ sở hữu chính sách

- **Chủ sở hữu văn bản:** Trưởng phòng Rủi ro AI (chịu sự giám sát của Giám đốc Rủi ro — `CRO`).
- **Cấp phê duyệt ban hành:** Ủy ban Quản trị AI (`UB_AI`), đồng thông qua với Hội đồng quản trị dữ liệu và báo cáo Hội đồng quản trị.
- **Hiệu lực và chu kỳ rà soát:** Phiên bản phác thảo `v0.1` ban hành tháng `2026-12`; rà soát định kỳ 12 tháng/lần (kỳ rà soát chính thức tiếp theo vào `2027-06` trước mốc mở thị trường Ba Lan và hiệu lực chuyển tiếp của QĐ 33/2026/QĐ-TTg, EU AI Act).
