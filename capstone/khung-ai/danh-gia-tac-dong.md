# Đánh giá tác động · A10 DriverFast · capstone

> Bản rút gọn theo cấu trúc trong `du-lieu/tom-tat-danh-gia-tac-dong.md`. Thay mọi “…” bằng nội dung của nhóm.
> Mức nghiêm trọng và khả năng: 1 thấp, 2 vừa, 3 cao. Đảo ngược được: `CO`, `KHONG` hoặc `MOT_PHAN`.
> Nộp trước Checkpoint 2 (Ngày 10). Chạy `python3 scripts/kiem_danh_gia.py capstone/khung-ai/danh-gia-tac-dong.md`.

## 1. Hệ thống và bối cảnh

- Mục đích và quyết định hệ thống đưa ra: Chấm và đề xuất duyệt hay từ chối hồ sơ ứng tuyển tài xế (`A10 DriverFast`). Theo EU AI Act hệ thống thuộc bậc `CAO` (Phụ lục III điểm 4(a)), còn theo Luật 134/2025/QH15 ở mức `THAP` (tuyển dụng chưa nằm trong QĐ 33/2026); nội bộ CaseCo xếp `CAP_3` (`R3a;R3b;R2a`).
- Ai dùng kết quả, có người duyệt trước không: Phòng Tuyển dụng tài xế (chủ hệ thống: `Trưởng phòng Tuyển dụng tài xế`) xem điểm gợi ý rồi nhân viên tuyển dụng chốt cuối. Ngoài dùng nội bộ ở Việt Nam, CaseCo còn bán thuê bao cho một hãng taxi ở Berlin (EU).
- Ai bị ảnh hưởng, bao nhiêu người, ở đâu: Ứng viên nộp hồ sơ lái xe tại Việt Nam (tập huấn luyện hiện có 977 hồ sơ giai đoạn 2025–2026) và ứng viên của hãng taxi đối tác ở Berlin.

## 2. Dùng lại từ DPIA

- Phần lấy từ DPIA Ngày 6 (luồng dữ liệu, cơ sở pháp lý, biện pháp bảo vệ dữ liệu): Dùng lại cách lập bản đồ luồng dữ liệu cá nhân và các cơ sở pháp lý xử lý hồ sơ ứng viên theo Luật 91/2025/QH15 (sự đồng ý theo Điều 9 trên 977 hồ sơ và xử lý để giao kết hợp đồng theo Điều 19(1)(d)), kèm quyền rút đồng ý, mã hóa, phân quyền RBAC/ABAC và lịch lưu giữ từ Ngày 5–6.
- Phần DPIA không trả lời được, nên phải đánh giá thêm ở đây: DPIA chỉ lo phần dữ liệu và rò rỉ thông tin, chưa xét được chuyện mô hình học theo nhãn tuyển dụng cũ (duyệt ít hơn cho tỉnh lân cận), dính biến đại diện (`khu_vuc`, `thiet_bi`, `ten_dem`), học kém ở nhóm ít mẫu (`nữ`, `≥50 tuổi`), hay việc ứng viên bị loại mà không hiểu lý do.

## 3. Tác hại

| Tác hại | Ai chịu | Nghiêm trọng (1–3) | Khả năng (1–3) | Đảo ngược được |
|---|---|---|---|---|
| Loại nhầm ứng viên ở tỉnh lân cận, ứng viên nữ hoặc người từ 50 tuổi trở lên do mô hình học lại thiên lệch nhãn cũ và biến đại diện (`khu_vuc`, `thiet_bi`, `tuoi`, `gioi_tinh`, `hon_nhan`) | Ứng viên tài xế tỉnh lân cận, nữ và nhóm ≥50 tuổi | 3 | 3 | MOT_PHAN |
| Dính rủi ro phân biệt đối xử gián tiếp trong tuyển dụng theo khoản 1 Điều 8 Bộ luật Lao động 2019 và thiếu kiểm soát dữ liệu theo Điều 10 EU AI Act | Ứng viên và chính CaseCo khi cung cấp sang thị trường Berlin | 3 | 2 | MOT_PHAN |
| Ứng viên bị đề xuất từ chối nhưng không nhận được lý do rõ ràng hay cách cải thiện để nộp lại (thiếu giải thích theo Điều 86 EU AI Act) | Ứng viên bị đánh rớt tại Việt Nam và Berlin | 2 | 3 | CO |

## 4. Quyền và lợi ích bị chạm tới

- Quyền bình đẳng khi tìm việc, không bị phân biệt đối xử theo giới tính, tuổi tác, tình trạng hôn nhân hay nơi ở (khoản 1 Điều 8 Bộ luật Lao động 2019; ngưỡng công bằng `DI >= 0,80`).
- Quyền được thông báo khi có AI hỗ trợ đánh giá, được người có thẩm quyền xem lại và được giải thích lý do từ chối bằng ngôn ngữ dễ hiểu (EU AI Act Điều 13, 14, 26(11), 86).

## 5. Biện pháp

| Cho tác hại | Biện pháp | Người chịu trách nhiệm |
|---|---|---|
| Loại nhầm ứng viên do nhãn cũ và biến đại diện | Gỡ các biến nhạy cảm và biến đại diện (`khu_vuc`, `thiet_bi`, `tuoi`, `gioi_tinh`, `hon_nhan`) khỏi mô hình; đo công bằng trước khi phát hành sao cho `DI >= 0,80` | Trưởng phòng Tuyển dụng tài xế |
| Phân biệt đối xử gián tiếp và thiếu hồ sơ EU | Tách riêng thuộc tính nhạy cảm sang nhánh kiểm định (Cramér's V < 0,20); làm đủ hồ sơ kỹ thuật, đánh giá sự phù hợp (Điều 43) và cử đại diện EU (Điều 22) trước khi bán ở Berlin | Trưởng phòng Tuyển dụng tài xế (phối hợp Pháp chế) |
| Ứng viên không biết lý do rớt và hướng khắc phục | Gửi thư từ chối nêu 2 lý do chính bằng lời thường (không nhắc tuổi, giới tính, quê quán, điện thoại) kèm điều kiện để đạt, đồng thời cho nhân viên tuyển dụng rà lại trong 24 giờ khi có khiếu nại | Trưởng phòng Tuyển dụng tài xế |

## 6. Rủi ro còn lại và đề xuất

- Rủi ro còn lại sau biện pháp: Mức vừa — ngay cả khi bỏ biến đại diện, nhóm từ 50 tuổi trở lên chỉ có 40 hồ sơ nên tỷ lệ duyệt dễ dao động ngẫu nhiên, và độ chính xác đo trên nhãn cũ có thể giảm nhẹ.
- Đề xuất: CHAP_NHAN_CO_DIEU_KIEN
- Điều kiện hoặc lý do: Chỉ cho chạy tiếp khi đáp ứng đủ 4 điểm: (1) dùng bộ đặc trưng mới đã bỏ biến đại diện và đạt `DI >= 0,80` trên các nhóm đủ mẫu; (2) nhân viên tuyển dụng duyệt tay toàn bộ hồ sơ bị đề xuất loại và gửi thư giải thích đúng mẫu; (3) Nhóm Kiểm định mô hình ký báo cáo kiểm định độc lập (`EV-KD`, `EV-CB`) trước 2027-03 để Ủy ban Quản trị AI và DPO duyệt; (4) hoàn tất hồ sơ kỹ thuật, đánh giá sự phù hợp và đại diện EU trước hạn 2/12/2027 cho hợp đồng Berlin.
