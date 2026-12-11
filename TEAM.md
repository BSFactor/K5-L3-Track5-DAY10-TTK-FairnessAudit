# TEAM · Track 5 · Day 10

- **Tên nhóm** TTK
- **Lớp** L3 Track 5
- **Nhóm đọc chéo Checkpoint 2 của chúng tôi**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 10 và Checkpoint 2 vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | Nguyenvantung04 | Nguyễn Văn Tùng | 2A202603471 | Phần A Lead (`kiem-dinh.md`), Phần B Mục 3, trọn gói bài Ngày 2–9 & `checkpoint-2.md` |
| 2 | phamtuan2xx3-alt | Phạm Quang Tuấn | 2A202603824 | `model-card.md` (10 mục), Charter Ngày 10, Phần B Mục 0/4/5/6, trình bày chính 5 phút |
| 3 | BSFactor | Nguyễn Nam Khánh | 2A202603871 | Runner script & `ket-qua/`, `dac-trung-v2.txt`, `lab-10.md`, Phần B Mục 1/2 & ghép `tra-loi.md`, `TEAM.md`, QA `labkit` |

## Vai trong ba chu trình và Lab 10

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-10/lab-10.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Biến đại diện | Nguyễn Văn Tùng | Phạm Quang Tuấn | Nguyễn Nam Khánh |
| Chu trình 2 · Đo công bằng | Phạm Quang Tuấn | Nguyễn Nam Khánh | Nguyễn Văn Tùng |
| Chu trình 3 · Thư từ chối | Nguyễn Nam Khánh | Nguyễn Văn Tùng | Phạm Quang Tuấn |
| Lab 10 | Nguyễn Văn Tùng | Phạm Quang Tuấn | Nguyễn Nam Khánh |
| Checkpoint 2 · người trình bày nếu được gọi | Phạm Quang Tuấn (chính) | Nguyễn Văn Tùng (dự bị) | Nguyễn Nam Khánh (hỗ trợ file/demo) |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @Nguyenvantung04

- Việc đã làm: Chốt trước chỉ số công bằng `DI >= 0.80` ở Mục 2 `ngay-10/kiem-dinh.md`, chép và rà soát toàn bộ di sản Ngày 2–9 (`so-dang-ky-ai.csv`, `chinh-sach-ai.md`, `danh-gia-tac-dong.md` cho DriverFast, `charter-v0.md` mục Ngày 2–9) cùng bản nháp `capstone/checkpoint-2.md`.
- Điều học được: Nếu không chốt trước thước đo công bằng và tách sẵn biến nhạy cảm khỏi tập huấn luyện, mô hình rất dễ học lại thiên lệch từ nhãn cũ qua các biến đại diện như khu vực hay dòng thiết bị.

### @phamtuan2xx3-alt

- Việc đã làm: Hoàn thiện bảng tính tay chu trình 2, model card đủ 10 mục, Charter Ngày 10 và Phần B mục 0/4/5/6; đối chiếu số liệu với kết quả v2, kiểm đếm lại phản hồi LLM và chuẩn bị ngay-10/trinh-bay-5-phut.md. Hỗ trợ hoàn thiện phần biến đại diện, báo cáo kiểm định, mục khiếu nại và bảng soát chéo A10 sau cùng. Tiêu chí DI khớp báo cáo nhóm; SLA xử lý khiếu nại vẫn là đề xuất nội bộ, chưa phải quyết định phê duyệt triển khai.
- Điều học được: Tỷ lệ duyệt ngang nhau có thể đi cùng chênh TPR; v2 đạt DI từng chiều nhưng giao thoa nữ nội thành vẫn có impact ratio 0.72. Đổi danh tính và gọi lại cùng lật 2/40 CV chưa đủ tách thiên lệch danh tính khỏi nhiễu, nên cần báo độ bất định và có người xem xét lại.

### @BSFactor

- Việc đã làm: Chạy pipeline v1/v2, so sánh phương án bỏ biến và trọng số, tạo bảy JSON Phần B, hoàn thiện phân tích giao thoa/Rashomon và QA thư từ chối.
- Điều học được: Bỏ biến khu vực cải thiện DI khu vực lên 0.99 nhưng không xóa hết chênh lệch; EO theo tuổi và PP theo khu vực vẫn cần được theo dõi cùng chất lượng nhãn lịch sử.
