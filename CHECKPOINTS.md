# Các chặng và điểm tự kiểm · Ngày 10

Mỗi chặng có một điểm kiểm tra. Chưa qua điểm kiểm tra thì gọi giảng viên trước khi sang chặng sau; hết giờ thì vẫn chữa theo đáp án.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| 0:10–0:30 | Chu trình 1 · Biến đại diện | `ngay-10/bien-dai-dien.csv`: F01–F10 có loại đại diện, quyết định, lý do | `python3 scripts/kiem_bien_dai_dien.py` không còn `✗`; nhóm nói được vì sao `ten_dem` là giới tính dù không có chữ “giới tính” |
| 0:30–0:50 | Chu trình 2 · Đo công bằng | `ngay-10/tinh-tay.md`: bảng hai nhóm và hai kết luận | `python3 scripts/kiem_tinh_tay.py` không còn `✗`; nhóm nói được vì sao cùng một mô hình vừa công bằng vừa không |
| 0:50–1:10 | Chu trình 3 · Thư từ chối | `ngay-10/thu-tu-choi.md` | `python3 scripts/kiem_thu_tu_choi.py` không còn `✗`; dòng cho Ủy ban nêu được lý do thật |
| 1:20–1:26 | Lab 10 · Bước 1 · Mô hình gốc | `ket-qua/v1-*`, mục 1 | Nhóm chỉ ra thuộc tính có DI thấp nhất |
| 1:26–1:34 | Lab 10 · Bước 2 · Chỉ số | mục 2 | Chỉ số và ngưỡng ghi **trước** khi thử giảm thiểu |
| 1:34–1:50 | Lab 10 · Bước 3 · Giảm thiểu | `ngay-10/dac-trung-v2.txt`, `ket-qua/v2-*`, mục 3 | Bảng so sánh v1, v2 in ra; mọi con số trong mục 3 khớp bảng |
| 1:50–1:58 | Lab 10 · Bước 4 · Giải thích | mục 4 | Hồ sơ chọn bị v2 từ chối; lý do không nhắc nơi ở, tuổi, giới tính |
| 1:58–2:06 | Lab 10 · Bước 5 · Model card, đề xuất | `capstone/khung-ai/model-card.md` mục 1–7, mục 5 | Bảng kết quả theo nhóm lấy từ `ket-qua/v2-cong-bang.md` |
| 2:06–2:10 | Lab 10 · Bước 6 · Ghi chép | `ngay-10/lab-10.md` | `python3 -m labkit` in `Sẵn sàng nộp` |
| Xong Phần A → 23:59 | Lab 10 · Phần B (7 mục) | `ngay-10/lab-10-phan-b/tra-loi.md`, `ket-qua/*giao-thoa*`, `rashomon.json`, `*khieu-nai*`, `v2-thieu-nhan-khau.json`, `llm-kiem-dinh.json` | Mọi số trong tờ trả lời lấy từ `ket-qua/`; mục 0 điền trước khi chạy script |
| 2:10–2:45 | Checkpoint 2 | model card đủ mười mục, `capstone/checkpoint-2.md`, mục “Công bằng và minh bạch của mô hình” trong Charter, bản Ngày 9 đã chép vào | `python3 -m labkit --checkpoint-2` in `Sẵn sàng nộp Checkpoint 2` |
