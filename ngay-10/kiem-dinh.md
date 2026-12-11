# Kiểm định công bằng DriverFast · Lab 10

> Điền sau từng bước của Lab. Số liệu chép từ `ket-qua/v1-cong-bang.md`, `ket-qua/v2-cong-bang.md`. Mã viết hoa chép đúng.
> Chạy `python3 scripts/kiem_kiem_dinh.py`.

## 1. Mô hình gốc

- Độ chính xác v1: 0.7083
- Nhóm và chỉ số đáng lo nhất: Khu vực, DI = 0.47; tỉnh lân cận có n=192 và tỷ lệ duyệt 0.29 so với nội thành n=427 và tỷ lệ duyệt 0.60, ngoại thành n=358 và tỷ lệ duyệt 0.60. EO khu vực 0.21; nhóm từ 50 tuổi n=40 có DI 0.78, cần kết luận dè dặt.

## 2. Chỉ số công bằng

- Chỉ số chính (DP, DI, EO, EODDS hoặc PP): DI
- Ngưỡng chấp nhận: >= 0.80
- Vì sao chọn chỉ số này cho DriverFast: Nhãn `duyet` cũ trong dữ liệu tuyển dụng có thể đã thiên lệch sẵn với ứng viên ở tỉnh lân cận hay nhóm ít hồ sơ. Nếu chọn `EO` hay `PP` thì sẽ bị phụ thuộc vào chính nhãn cũ đó, còn `DI` so thẳng tỷ lệ được duyệt giữa nhóm thấp nhất và nhóm cao nhất nên nhìn ra chênh lệch cơ hội rõ hơn. Mức `>= 0.80` lấy theo quy tắc bốn phần năm (1978) và ngưỡng nhóm đã đặt từ Ngày 7; khi chạy vẫn sẽ xem thêm `EO` để biết mô hình có bỏ sót người đạt chuẩn không.

## 3. Giảm thiểu

- Cách (BO_BIEN, TRONG_SO hoặc NGUONG_NHOM; nhiều cách nối bằng ;): BO_BIEN
- Lệnh đã chạy: py -X utf8 scripts/huan_luyen.py --ten v2 --cau-hinh ngay-10/dac-trung-v2.txt; py -X utf8 scripts/do_cong_bang.py --ten v2 --so-sanh v1
- Chỉ số chính trước (v1) và sau (v2), theo từng nhóm: DI giới tính 0.85 → 0.91; DI nhóm tuổi 0.78 → 0.95; DI khu vực 0.47 → 0.99.
- Độ chính xác v2: 0.6919
- Đánh đổi: Độ chính xác so với nhãn tuyển dụng cũ giảm 1.64 điểm phần trăm; nhãn này có thể đã thiên lệch. V2 chỉ giữ điểm kiểm tra, vi phạm, kinh nghiệm và loại xe; không dùng cân trọng số hay ngưỡng nhóm. DI từng chiều đạt ngưỡng nhưng EO tuổi tăng 0.03 → 0.16, PP khu vực tăng 0.01 → 0.21, PP giới tăng 0.10 → 0.14. Giao thoa nữ nội thành n=55 có tỷ lệ duyệt 0.42, impact ratio 0.72 và KTC [0.45, 1.06]; không đủ để kết luận đạt hoặc bất lợi chắc chắn. Nhóm từ 50 tuổi chỉ n=40; thiếu kinh nghiệm có thể còn mang tín hiệu giới, phải cải thiện dữ liệu và nhãn thay vì chỉ bỏ cột.

## 4. Giải thích

- Hồ sơ (mã một hồ sơ v2 từ chối): H00908
- Hai lý do chính, viết cho ứng viên: Điểm bài kiểm tra của bạn còn thấp so với yêu cầu xét duyệt; hồ sơ đang ghi nhận một lần vi phạm giao thông làm giảm đánh giá an toàn. Bạn có thể yêu cầu nhân viên kiểm tra lại thông tin nếu có sai sót.
- Điều gì sẽ đổi kết quả: Nếu thi lại và nâng điểm bài kiểm tra từ 60 lên ít nhất 81, công cụ hiện tại sẽ chuyển sang đề xuất duyệt khi các thông tin khác giữ nguyên. Đây là kết quả thử trên công cụ, chưa phải cam kết được tuyển; nhân viên sẽ xem xét hồ sơ và bằng chứng của bạn.

Giải thích trên dùng mô hình toàn bộ trong v2-mo-hinh.json, không phải mô hình từng fold; đã xác nhận H00908 cũng bị từ chối trong v2-du-doan.csv. Không đề nghị sửa lịch sử vi phạm sai sự thật.

## 5. Đề xuất cho Ủy ban

- Đề xuất (DUYET, DUYET_CO_DIEU_KIEN hoặc TRA_LAI): DUYET_CO_DIEU_KIEN
- Điều kiện hoặc việc còn phải làm: Chỉ đề nghị thử nghiệm có người duyệt, chưa tự động từ chối cuối cùng. Trưởng phòng Tuyển dụng tài xế phải (1) cho bổ sung và xác minh kinh nghiệm thật, kiểm tra tỷ lệ thiếu theo nhóm; (2) xây nhãn năng lực có kiểm chứng thay vì chỉ lặp quyết định cũ; (3) giao Kiểm định độc lập kiểm tra lại dữ liệu mới, nhóm giao thoa và độ bất định trước phát hành và mỗi khi thay đổi; (4) nhân viên xem lại mọi đề xuất loại, gửi lý do đúng hồ sơ và mở kênh khiếu nại; (5) công bố SLA đề xuất xác nhận trong 2 ngày làm việc, trả lời trong 5 ngày làm việc và trình Ủy ban cùng DPO duyệt. Chưa có bằng chứng hoàn thành những điều kiện này nên đề xuất không phải quyết định cho phép triển khai.
