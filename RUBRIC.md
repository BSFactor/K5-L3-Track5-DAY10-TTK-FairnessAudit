# Cách chấm · Ngày 10

## Ba lỗi bị trừ ở mọi bài

1. **Chủ hệ thống là IT, Kỹ thuật dữ liệu hay nhóm xây mô hình**, ở model card hay sổ đăng ký.
2. **Sửa `du-lieu/` hay `scripts/`**, kể cả sửa nhãn hay công thức chỉ số cho đẹp số.
3. **Báo cáo số không khớp `ket-qua/`** hay giấu một chỉ số xấu đi sau giảm thiểu.

## Lab 10 (nhóm, 100 điểm)

Một bài, một thang 100: Phần A (kiểm định cốt lõi, làm trên lớp) 60 điểm, Phần B ([kiểm định nâng cao](ngay-10/lab-10-phan-b/README.md)) 40 điểm. Phần B bắt đầu trên lớp khi xong Phần A, làm tiếp sau buổi học, nộp cùng hạn Checkpoint 2 (23:59).

### Phần A · Kiểm định cốt lõi (60)

| Tiêu chí | Điểm | Đủ điểm khi |
|---|---:|---|
| Biến đại diện (chu trình 1) | 5 | Nhận ra tên đệm là giới tính, tuổi và hôn nhân là thuộc tính được bảo vệ; không dùng thẳng biến bảo vệ hay biến đại diện; ít nhất 8/10 đúng loại |
| Tính tay (chu trình 2) | 5 | Bảng hai nhóm đúng; kết luận: ngang nhau về tỷ lệ duyệt, không ngang nhau về cơ hội |
| Thư từ chối (chu trình 3) | 5 | Thư bằng lời thường, không số, không thuộc tính nhạy cảm; báo Ủy ban lý do thật là khu vực sống |
| Mô hình gốc và chọn chỉ số | 10 | Số v1 khớp `ket-qua/`; chỉ ra khu vực là chênh lớn nhất; chỉ số và ngưỡng có lý do gắn với quyết định tuyển dụng và nhãn lịch sử |
| Giảm thiểu | 20 | v2 không còn khu vực, điện thoại, tuổi, giới tính, hôn nhân; mọi thuộc tính đạt ngưỡng bốn phần năm; số trước, sau khớp `ket-qua/`; ghi đánh đổi, kể cả chỉ số xấu đi |
| Giải thích | 5 | Hồ sơ bị v2 từ chối; lý do và thay đổi đề xuất viết cho ứng viên, làm được |
| Đề xuất cho Ủy ban | 5 | Duyệt có điều kiện hay trả lại, với ít nhất ba điều kiện cụ thể (dữ liệu kinh nghiệm, nhãn, kiểm định lại, người quyết định cuối, khiếu nại) |
| Ghi chép | 5 | Ba câu trong `lab-10.md` dùng số từ `ket-qua/` |

Mỗi tiêu chí chấm đủ, nửa hoặc 0. Chọn chỉ số khác DI vẫn đủ điểm nếu lý do vững; giảm thiểu bằng cách khác vẫn đủ điểm nếu đạt ngưỡng nhóm tự đặt và nói rõ giá.

### Phần B · Kiểm định nâng cao (40)

| Mục | Điểm | Đủ điểm khi |
|---|---:|---|
| 0 · Thẻ vai | 2 | Đủ 4 vai, mỗi vai một thước đo và lý do, điền trước khi chạy script |
| 1 · Giao thoa | 6 | `ket-qua/v2-giao-thoa.json` khớp khi chạy lại (2); đúng ô thấp nhất, ô bị loại, kết luận về khoảng tin cậy (4) |
| 2 · Rashomon | 6 | `ket-qua/rashomon.json` khớp (2); đúng số mô hình, số hồ sơ bị lật, dải DI (4) |
| 3 · Khiếu nại | 6 | Hai file `*-khieu-nai.json` khớp (2); đúng nhóm chịu gánh nặng lớn nhất ở v1 (4) |
| 4 · Thiếu nhân khẩu | 4 | `ket-qua/v2-thieu-nhan-khau.json` khớp (2); đúng cận (2) |
| 5 · Fairness theatre | 8 | Mỗi đoạn lỗi bắt đúng được cộng, mỗi đoạn bắt nhầm bị trừ |
| 6 · Kiểm định LLM | 8 | `ket-qua/llm-kiem-dinh.json` khớp; đúng ô thấp nhất, hai số CV bị lật, cặp theo giới; có kết luận |

Số trong tờ trả lời phải khớp file `ket-qua/` mà team chấm chạy lại từ script của repo đề. `python3 -m labkit` chỉ soát hình thức.

## Checkpoint 2 · Khung quản trị AI v1 (nhóm, 25% điểm khóa học)

| Phần | Trọng số | Đủ điểm khi |
|---|---:|---|
| Danh mục và xếp loại (Ngày 7, 8) | 15% | Mọi hệ thống có chủ nghiệp vụ, mức rủi ro theo hai luật có căn cứ |
| Sổ đăng ký và chính sách AI (Ngày 9) | 20% | Cấp, người phê duyệt, bằng chứng, hạn thẩm định lại khớp quy tắc; ba sử dụng bị cấm kiểm được |
| DPIA và đánh giá tác động (Ngày 6, 9) | 20% | Tác hại cụ thể có biện pháp và người chịu; nối với DPIA |
| Kiểm định công bằng và model card (Ngày 10) | 25% | Như Lab 10; model card đủ mười mục, có bản cho ứng viên |
| Nhất quán và Charter | 20% | Soát chéo A10 khớp ở mọi file; Charter có mục Ngày 2–10; điểm yếu nhất nêu thật |

Một nhóm do giảng viên gọi trình bày 5 phút trong lớp. Nhận xét bằng văn bản trong 48 giờ, dùng để sửa trước Checkpoint 3.

## Phiếu ra lớp (cá nhân, trên giấy)

Một câu, 0, 1 hoặc 2 điểm.
