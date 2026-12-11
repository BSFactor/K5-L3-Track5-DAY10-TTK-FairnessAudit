# Checkpoint 2 · Khung quản trị AI v1 · Nhóm TTK

> Phiếu tự kiểm trước khi nộp Checkpoint 2 (25% điểm khóa học). Mỗi dòng: đường dẫn tới bằng chứng (trong fork này, hoặc ghi rõ fork Ngày nào)
> và một câu nhóm tự đánh giá. Không còn ô “…” trước khi chạy `python3 -m labkit --checkpoint-2`.

| Phần | Bằng chứng (đường dẫn) | Nhóm tự đánh giá (một câu) |
|---|---|---|
| Danh mục AI (Ngày 7) | capstone/khung-ai/danh-muc-ai.csv | Đủ 7 hệ thống AI chính thức, chủ sở hữu đều là chức danh nghiệp vụ chứ không giao cho IT hay Data Engineering. |
| Xếp loại rủi ro theo hai luật (Ngày 8) | capstone/khung-ai/xep-loai-rui-ro.csv | Đã xếp đủ 7 hệ thống theo EU AI Act và Luật 134/2025/QH15 (EU có 3 hệ thống `CAO` là A05, A08, A10; Việt Nam có 0). |
| Sổ đăng ký AI và chính sách AI (Ngày 9) | capstone/khung-ai/so-dang-ky-ai.csv, capstone/khung-ai/chinh-sach-ai.md | Sổ đăng ký ghi đủ 7 hệ thống (4 `CAP_3`, 3 `CAP_2`), khớp với bản chính sách 9 mục và 5 điều cấm `CM1–CM5`. |
| DPIA (Ngày 6) | `ngay-06/dpia.md` (fork Ngày 6: `NguyenQuangDao/K5-L3-Track5-DAY06-DTK-PrivacyLaw`) | Đã làm đủ 6 bước DPIA cho FaceCheck và SafeScore với kết luận `DUNG` bản v0.9 tới khi xử lý xong 5 điều kiện về dữ liệu và chuyển ra nước ngoài. |
| Đánh giá tác động AI (Ngày 9) | capstone/khung-ai/danh-gia-tac-dong.md | Đã hoàn thiện đánh giá tác động cho `A10 DriverFast`, giữ phần cơ sở pháp lý từ DPIA Ngày 6 và thêm 3 tác hại thuật toán cùng biện pháp cho `Trưởng phòng Tuyển dụng tài xế`. |
| Kiểm định công bằng (Ngày 10) | ngay-10/kiem-dinh.md | Đã chốt trước chỉ số công bằng `DI >= 0.80` ở Mục 2; các mục số liệu `v1`/`v2` và giải thích hồ sơ sẽ điền nốt khi chạy mô hình trong lớp. |
| Model card (Ngày 10) | capstone/khung-ai/model-card.md | Đang chờ hoàn thiện đủ 10 mục (gồm bản tóm tắt cho ứng viên) trong buổi học để khớp số liệu `v2` và chủ hệ thống `Trưởng phòng Tuyển dụng tài xế`. |

## Soát chéo DriverFast (A10)

Cùng một hệ thống phải mang cùng thông tin ở mọi nơi. Ghi giá trị nhóm dùng ở từng file; cột cuối là `CO` hoặc `KHONG`.

| Thông tin | danh-muc-ai.csv | xep-loai-rui-ro.csv | so-dang-ky-ai.csv | danh-gia-tac-dong.md | model-card.md | Khớp? |
|---|---|---|---|---|---|---|
| Chủ hệ thống | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Chờ Tuấn điền Mục 1 (chuẩn: Trưởng phòng Tuyển dụng tài xế) | KHONG |
| Mức rủi ro (bậc EU, mức Việt Nam, cấp nội bộ) | tác động CAO | EU CAO, VN THAP | EU CAO, VN THAP, nội bộ CAP_3 | EU CAO, VN THAP, nội bộ CAP_3 | Chờ Tuấn điền (chuẩn: EU CAO, VN THAP, CAP_3) | KHONG |
| Tác hại hay chỉ số công bằng chính | thiên lệch khu vực/tuổi, nhân viên duyệt cuối | EU-RM; EU-DG; EU-HO; EU-CA; EU-AR | R3a;R3b;R2a (chờ kiểm định `2027-03`) | loại nhầm ứng viên tỉnh lân cận/nữ/≥50 tuổi; `DI >= 0,80` | Chờ Tuấn điền Mục 4 & 7 (chuẩn: `DI >= 0,80`) | KHONG |

## Điểm yếu nhất nhóm tự thấy

Bốn hệ thống `CAP_3` (`A05`, `A08`, `A10`, `A11`) đều đang ở trạng thái `CHUA` kiểm định độc lập (`EV-KD`); riêng `A10 DriverFast` vẫn cần hoàn tất bước chạy kiểm định `v2`, `model-card.md` và mục Ngày 10 của Charter trước khi chốt Checkpoint 2.
