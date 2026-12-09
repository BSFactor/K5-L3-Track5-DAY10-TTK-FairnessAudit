# Lab 10+ · Kiểm định công bằng nâng cao (module cộng thêm, ~90 phút)

Ở Lab 10, nhóm đã đo DI, EO, PP theo **từng** thuộc tính và thử giảm thiểu. Module này đặt thêm bốn câu hỏi mà một kiểm toán viên thật sẽ hỏi. Module làm sau Lab 10, chấm riêng trên thang 100 và không thay đổi điểm Lab 10.

| # | Câu hỏi | Kỹ thuật | Lệnh | Phút |
|---|---|---|---|---|
| 0 | Trước khi xem số: mỗi vai muốn thước đo nào? | Thẻ vai + cây chọn thước đo (DSSG Fairness Tree) | — (điền mục 0 tờ trả lời) | 10 |
| 1 | Từng chiều qua ngưỡng, nhưng **giao** nhau thì sao? | Impact ratio giao thoa giới × khu vực, khoảng tin cậy bootstrap, quy tắc loại ô dưới 2% (NYC Local Law 144) | `python3 scripts/giao_thoa.py --ten v1` rồi `--ten v2` | 15 |
| 2 | Mô hình "buộc phải" như vậy à? | Thí nghiệm Rashomon: 20 mô hình gần cùng độ chính xác | `python3 scripts/rashomon.py --cau-hinh ngay-10/dac-trung-v2.txt` | 15 |
| 3 | Người bị từ chối có cách nào để được duyệt? | Đường khiếu nại (actionable recourse) và gánh nặng theo nhóm | `python3 scripts/khieu_nai.py --ten v1` rồi `--ten v2` | 15 |
| 4 | Không có cột giới tính thì kiểm định thế nào? | Cận DI khi thiếu nhân khẩu học, không đoán dữ liệu | `python3 scripts/thieu_nhan_khau.py --ten v2` | 10 |
| 5 | Báo cáo kiểm định "đẹp" có đáng tin không? | Bắt lỗi "fairness theatre" trong [`bao-cao-nha-cung-cap.md`](bao-cao-nha-cung-cap.md) | — | 20 |
| 6 | Ghi tờ trả lời, commit `ket-qua/` và [`tra-loi.md`](tra-loi.md), push | | | 5 |

Cần có sẵn `ket-qua/v1-*` và `ket-qua/v2-*` từ Lab 10. Mọi phép ngẫu nhiên đã cố định hạt giống: chạy lại cho đúng số cũ.

## Đọc kết quả

- **Impact ratio** = tỷ lệ duyệt của ô ÷ tỷ lệ duyệt của ô cao nhất. Dưới 0,8 là dấu hiệu bất lợi (quy tắc 4/5). Nếu **cả khoảng tin cậy** nằm dưới 0,8 thì chắc chắn; nếu khoảng chứa 0,8 thì chưa đủ bằng chứng, cần thêm dữ liệu chứ không phải kết luận "đạt".
- **Ô dưới 2%** được phép bỏ khỏi tỷ số, nhưng báo cáo **phải** ghi lý do, số hồ sơ và tỷ lệ duyệt của ô đó. Bỏ im lặng là lỗi.
- **Tập Rashomon**: các mô hình có độ chính xác cách mô hình tốt nhất không quá 1 điểm %. Nếu trong tập có mô hình ít phân biệt hơn, thì câu "mô hình tốt nhất buộc phải chênh như vậy" không đứng vững (lập luận *less discriminatory alternative*).
- **Đường khiếu nại** chỉ đổi thứ ứng viên tự làm được (thi lại, khai kinh nghiệm). Không bao giờ "đổi khu vực" hay "đổi giới tính". Nếu một nhóm phải thêm nhiều điểm hơn hẳn để được duyệt, đó là bất công dù DI đạt.
- **Thiếu nhân khẩu học**: không được đoán giới tính từ tên hay ảnh (Local Law 144 cấm dùng dữ liệu suy đoán). Thay vào đó báo **khoảng** DI có thể có.

## Chấm điểm (100)

| Phần | Điểm | Cách chấm |
|---|---|---|
| 0 · Thẻ vai | 10 | Đủ 4 vai, mỗi vai một thước đo và lý do |
| 1 · Giao thoa | 20 | `ket-qua/v2-giao-thoa.json` khớp khi team chấm chạy lại (10); tờ trả lời nêu đúng ô thấp nhất, ô bị loại và kết luận về khoảng tin cậy (10) |
| 2 · Rashomon | 20 | `ket-qua/rashomon.json` khớp (10); tờ trả lời đúng số hồ sơ bị lật và dải DI (10) |
| 3 · Khiếu nại | 20 | `ket-qua/v1-khieu-nai.json`, `v2-khieu-nai.json` khớp (10); tờ trả lời đúng nhóm chịu gánh nặng lớn nhất ở v1 (10) |
| 4 · Thiếu nhân khẩu | 10 | `ket-qua/v2-thieu-nhan-khau.json` khớp (5); tờ trả lời đúng cận (5) |
| 5 · Fairness theatre | 20 | So danh sách đoạn lỗi với đáp án: mỗi đoạn đúng được cộng, mỗi đoạn bắt nhầm bị trừ |

## Nguồn

- NYC DCWP, [quy tắc AEDT (Local Law 144)](https://rules.cityofnewyork.us/rule/automated-employment-decision-tools-2/): impact ratio theo nhóm giao thoa, ô dưới 2%, cấm dữ liệu suy đoán.
- [Auditing the Audits (FAccT 2025)](https://facctconference.org/static/docs/facct2025-206archivalpdfs/facct2025-final14-acmpaginated.pdf) và [Null Compliance (FAccT 2024)](https://facctconference.org/static/papers24/facct24-113.pdf): kiểm định thật bỏ sót ô nhỏ, tỷ số dưới 0,8 đến từ phân tích giao thoa.
- Dai, Ravishankar, Yuan, Neill, Black, [Be Intentional About Fairness! (arXiv:2501.15634, EAAMO 2025)](https://arxiv.org/abs/2501.15634); Gillis, Meursault, Ustun, *Operationalizing the Search for Less Discriminatory Alternatives in Fair Lending* (FAccT 2024, doi:10.1145/3630106.3658912); [What Constitutes a Less Discriminatory Algorithm? (arXiv:2412.18138)](https://arxiv.org/abs/2412.18138).
- Ustun, Spangher, Liu, [Actionable Recourse in Linear Classification (FAT* 2019, arXiv:1809.06514)](https://arxiv.org/abs/1809.06514).
- DSSG, [Fairness Tree và Aequitas](https://github.com/dssg/fairness_tutorial); Schönbrodt và cộng sự, [hoạt động lớp học về công bằng (Teaching Statistics 2026)](https://onlinelibrary.wiley.com/doi/10.1111/test.70016), web app [kiwi.schule/fairness](https://kiwi.schule/fairness/).
