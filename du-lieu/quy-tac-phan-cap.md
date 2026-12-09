# Quy tắc tiếp nhận và phân cấp hệ thống AI của CaseCo

> Trích chính sách AI của CaseCo, bản được Ủy ban Quản trị AI thông qua (hư cấu). Dùng cho Lab 9; Ngày 10 dùng để soát sổ đăng ký ở Checkpoint 2. Không sửa file này.

Mọi hệ thống AI mới, và mọi thay đổi mục đích của hệ thống cũ, đều đi qua **phiếu tiếp nhận** trước khi được xây hay mua. Phòng Rủi ro AI nhận phiếu, sàng lọc, phân cấp và ghi vào **sổ đăng ký AI**. Cấp quyết định ai phê duyệt và cần bằng chứng gì.

## Bước 1 · Sàng lọc sử dụng bị cấm (R0)

Đề xuất thuộc một trong các mục dưới đây thì **từ chối ngay ở bước tiếp nhận**, không phân cấp tiếp. Trưởng phòng Rủi ro AI ghi nhận và báo Ủy ban Quản trị AI.

| Mã | CaseCo không dùng AI để |
|---|---|
| CM1 | Suy luận cảm xúc, thái độ, mức hài lòng của tài xế hay nhân viên từ khuôn mặt, giọng nói hay dữ liệu sinh trắc. Ngoại lệ duy nhất: phát hiện buồn ngủ, mất tập trung vì an toàn, đã được Ủy ban duyệt riêng |
| CM2 | Dùng dân tộc, tôn giáo, quốc tịch, hay một biến thay thế cho chúng (như quê quán, họ), trong bất kỳ quyết định nào về một người |
| CM3 | Cho điểm một người từ hành vi ngoài nền tảng CaseCo (mạng xã hội, danh bạ) để quyết định họ được dùng dịch vụ hay được nhận việc |
| CM4 | Thu thập ảnh khuôn mặt không chọn lọc từ internet hay camera để xây dữ liệu nhận dạng |
| CM5 | Thao túng người dùng bằng kỹ thuật họ không nhận ra để họ làm điều có hại cho chính họ, như nhận cuốc khi đã quá giờ lái an toàn |

CM1, CM3, CM4, CM5 tương ứng với hành vi bị cấm ở EU AI Act Điều 5; CM2 đi xa hơn luật, là lựa chọn của CaseCo sau bài học vụ trợ cấp chăm sóc trẻ ở Hà Lan.

## Bước 2 · Phân cấp

Xét từ cấp cao xuống. Ghi **mọi** quy tắc khớp vào cột `quy_tac`.

| Cấp | Khi nào (chỉ cần một quy tắc khớp) |
|---|---|
| `CAP_3` (cao) | **R3a** Bậc EU AI Act là rủi ro cao, hoặc mức theo Luật 134/2025 là cao (Ngày 8) · **R3b** Hệ thống ra hoặc hỗ trợ quyết định về việc làm, thu nhập, khóa tài khoản hay quyền dùng dịch vụ của một người cụ thể · **R3c** Xử lý dữ liệu sinh trắc học |
| `CAP_2` (trung bình) | Không thuộc cấp 3, và: **R2a** xử lý dữ liệu cá nhân · **R2b** tương tác với khách hàng hay tài xế, hoặc cho họ thấy nội dung do AI tạo · **R2c** dùng mô hình hay dịch vụ AI của bên thứ ba |
| `CAP_1` (thấp) | **R1** Không khớp quy tắc nào ở trên |
| `CAM` | **R0** Khớp một mục CM ở bước 1 |

## Bước 3 · Ai phê duyệt, cần bằng chứng gì

Mã người phê duyệt trong `du-lieu/nguoi-phe-duyet.csv`, mã bằng chứng trong `du-lieu/bang-chung.csv`.

| Cấp | Người phê duyệt | Bằng chứng tối thiểu trước khi phê duyệt | Thẩm định lại |
|---|---|---|---|
| `CAP_3` | `UB_AI`, sau khi `KD` ký báo cáo kiểm định; thêm `DPO` nếu có dữ liệu cá nhân | `EV-HS`, `EV-AIIA`, `EV-DS`, `EV-KD`, `EV-MC`, `EV-GS`, `EV-CN`, `EV-PC`; thêm `EV-DPIA` nếu có dữ liệu cá nhân, `EV-NCC` nếu dùng bên thứ ba | 12 tháng sau khi chạy, hoặc khi đổi mục đích |
| `CAP_2` | `RR_AI`; thêm `DPO` nếu khớp R2a | `EV-HS`, `EV-TDG`; thêm `EV-DPIA` nếu R2a, `EV-MB` nếu R2b, `EV-NCC` nếu R2c | 24 tháng, hoặc khi đổi mục đích |
| `CAP_1` | `CHU_HT` | `EV-HS`, `EV-TDG` | Khi đổi mục đích (`KHI_DOI_MUC_DICH`) |
| `CAM` | `RR_AI` ghi nhận việc từ chối | `EV-HS` | Không áp dụng (`KHONG`) |

## Ba quy tắc tách nhiệm vụ

1. Người đề xuất (chủ hệ thống) không tự phê duyệt hệ thống cấp 2 hay cấp 3.
2. Nhóm Kiểm định mô hình (`KD`) **không phê duyệt**: họ ký báo cáo kiểm định, Ủy ban quyết định. Nhóm Kiểm định báo cáo cho Giám đốc Rủi ro, không báo cáo cho Giám đốc Công nghệ.
3. Chủ hệ thống ghi trong sổ là một **chức danh nghiệp vụ**, không phải IT hay Kỹ thuật dữ liệu.

## Kết quả tiếp nhận

| Mã | Nghĩa |
|---|---|
| `TIEP_NHAN` | Đưa vào đường phê duyệt của cấp đã xếp, ghi vào sổ đăng ký với trạng thái chờ phê duyệt |
| `BO_SUNG` | Phiếu thiếu thông tin để phân cấp; trả lại người đề xuất |
| `TU_CHOI` | Thuộc sử dụng bị cấm; ghi vào sổ để lần sau nhận ra |
