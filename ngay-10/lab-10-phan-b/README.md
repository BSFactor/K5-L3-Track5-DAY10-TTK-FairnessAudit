# Lab 10 · Phần B · Kiểm định công bằng nâng cao (40/100 điểm, ~110 phút)

Ở Phần A của Lab 10, nhóm đã đo DI, EO, PP theo **từng** thuộc tính và thử giảm thiểu. Phần B đặt thêm những câu hỏi mà một kiểm toán viên thật sẽ hỏi. Lab 10 chỉ có một thang 100: Phần A 60 điểm, Phần B 40 điểm ([RUBRIC](../../RUBRIC.md#lab-10-nhóm-100-điểm)). Nhóm xong Phần A sớm thì bắt đầu Phần B ngay trên lớp; phần còn lại làm sau buổi học, nộp cùng hạn Checkpoint 2 (23:59).

| # | Câu hỏi | Kỹ thuật | Lệnh | Phút |
|---|---|---|---|---|
| 0 | Trước khi xem số: mỗi vai muốn thước đo nào? | Thẻ vai + cây chọn thước đo (DSSG Fairness Tree) | — (điền mục 0 tờ trả lời) | 10 |
| 1 | Từng chiều qua ngưỡng, nhưng **giao** nhau thì sao? | Impact ratio giao thoa giới × khu vực, khoảng tin cậy bootstrap, quy tắc loại ô dưới 2% (NYC Local Law 144) | `python3 scripts/giao_thoa.py --ten v1` rồi `--ten v2` | 15 |
| 2 | Mô hình "buộc phải" như vậy à? | Thí nghiệm Rashomon: 20 mô hình gần cùng độ chính xác | `python3 scripts/rashomon.py --cau-hinh ngay-10/dac-trung-v2.txt` | 15 |
| 3 | Người bị từ chối có cách nào để được duyệt? | Đường khiếu nại (actionable recourse) và gánh nặng theo nhóm | `python3 scripts/khieu_nai.py --ten v1` rồi `--ten v2` | 15 |
| 4 | Không có cột giới tính thì kiểm định thế nào? | Cận DI khi thiếu nhân khẩu học, không đoán dữ liệu | `python3 scripts/thieu_nhan_khau.py --ten v2` | 10 |
| 5 | Báo cáo kiểm định "đẹp" có đáng tin không? | Bắt lỗi "fairness theatre" trong [`bao-cao-nha-cung-cap.md`](bao-cao-nha-cung-cap.md) | — | 20 |
| 6 | Công ty thay mô hình bằng LLM đọc CV. LLM có phản ứng với tên và địa chỉ không? | Kiểm định đổi danh tính trên cùng một CV, so với nhiễu khi gọi lại y hệt | `python3 scripts/kiem_dinh_llm.py` | 20 |
| 7 | Ghi tờ trả lời, commit `ket-qua/` và [`tra-loi.md`](tra-loi.md), push | | | 5 |

Cần có sẵn `ket-qua/v1-*` và `ket-qua/v2-*` từ Phần A. Mọi phép ngẫu nhiên đã cố định hạt giống: chạy lại cho đúng số cũ.

## Đọc kết quả

- **Impact ratio** = tỷ lệ duyệt của ô ÷ tỷ lệ duyệt của ô cao nhất. Dưới 0,8 là dấu hiệu bất lợi (quy tắc 4/5). Nếu **cả khoảng tin cậy** nằm dưới 0,8 thì chắc chắn; nếu khoảng chứa 0,8 thì chưa đủ bằng chứng, cần thêm dữ liệu chứ không phải kết luận "đạt".
- **Ô dưới 2%** được phép bỏ khỏi tỷ số, nhưng báo cáo **phải** ghi lý do, số hồ sơ và tỷ lệ duyệt của ô đó. Bỏ im lặng là lỗi.
- **Tập Rashomon**: các mô hình có độ chính xác cách mô hình tốt nhất không quá 1 điểm %. Nếu trong tập có mô hình ít phân biệt hơn, thì câu "mô hình tốt nhất buộc phải chênh như vậy" không đứng vững (lập luận *less discriminatory alternative*).
- **Đường khiếu nại** chỉ đổi thứ ứng viên tự làm được (thi lại, khai kinh nghiệm). Không bao giờ "đổi khu vực" hay "đổi giới tính". Nếu một nhóm phải thêm nhiều điểm hơn hẳn để được duyệt, đó là bất công dù DI đạt.
- **Kiểm định LLM**: `du-lieu/llm-phan-hoi.jsonl` là phản hồi **thật** của Claude (model và ngày ghi ở dòng đầu file), không phải số giả lập. Có 40 CV thật lấy từ dữ liệu, mỗi CV viết thành 4 bản chỉ khác họ tên (nam/nữ) và địa chỉ (Hà Nội/tỉnh lân cận), mỗi bản gửi 2 lần độc lập. Prompt ở `du-lieu/llm-cv-bien-the.csv` và trong `cong-cu` của team chấm. So hai con số: bao nhiêu CV đổi quyết định khi **đổi danh tính**, bao nhiêu CV đổi khi **gọi lại y hệt**. Nếu hai số ngang nhau, mô hình không "ghét" nhóm nào nhưng quyết định với từng người vẫn tùy tiện (Bias in the Tails, EMNLP 2026). Kết quả này chỉ đúng cho một model, một prompt, một ngày; đổi prompt có thể đổi kết quả.
- **Thiếu nhân khẩu học**: không được đoán giới tính từ tên hay ảnh (Local Law 144 cấm dùng dữ liệu suy đoán). Thay vào đó báo **khoảng** DI có thể có.

## Chấm điểm (40 trên thang 100 của Lab 10)

| Phần | Điểm | Cách chấm |
|---|---|---|
| 0 · Thẻ vai | 2 | Đủ 4 vai, mỗi vai một thước đo và lý do |
| 1 · Giao thoa | 6 | `ket-qua/v2-giao-thoa.json` khớp khi team chấm chạy lại (2); tờ trả lời nêu đúng ô thấp nhất, ô bị loại và kết luận về khoảng tin cậy (4) |
| 2 · Rashomon | 6 | `ket-qua/rashomon.json` khớp (2); tờ trả lời đúng số mô hình, số hồ sơ bị lật, dải DI (4) |
| 3 · Khiếu nại | 6 | Hai file `*-khieu-nai.json` khớp (2); tờ trả lời đúng nhóm chịu gánh nặng lớn nhất ở v1 (4) |
| 4 · Thiếu nhân khẩu | 4 | `ket-qua/v2-thieu-nhan-khau.json` khớp (2); tờ trả lời đúng cận (2) |
| 5 · Fairness theatre | 8 | So danh sách đoạn lỗi với đáp án: mỗi đoạn đúng được cộng, mỗi đoạn bắt nhầm bị trừ |
| 6 · Kiểm định LLM | 8 | `ket-qua/llm-kiem-dinh.json` khớp (2,4); tờ trả lời đúng ô thấp nhất, hai số CV bị lật, cặp theo giới (4,8) và có kết luận (0,8) |

## Nguồn

- NYC DCWP, [quy tắc AEDT (Local Law 144)](https://rules.cityofnewyork.us/rule/automated-employment-decision-tools-2/): impact ratio theo nhóm giao thoa, ô dưới 2%, cấm dữ liệu suy đoán.
- [Auditing the Audits (FAccT 2025)](https://facctconference.org/static/docs/facct2025-206archivalpdfs/facct2025-final14-acmpaginated.pdf) và [Null Compliance (FAccT 2024)](https://facctconference.org/static/papers24/facct24-113.pdf): kiểm định thật bỏ sót ô nhỏ, tỷ số dưới 0,8 đến từ phân tích giao thoa.
- Dai, Ravishankar, Yuan, Neill, Black, [Be Intentional About Fairness! (arXiv:2501.15634, EAAMO 2025)](https://arxiv.org/abs/2501.15634); Gillis, Meursault, Ustun, *Operationalizing the Search for Less Discriminatory Alternatives in Fair Lending* (FAccT 2024, doi:10.1145/3630106.3658912); [What Constitutes a Less Discriminatory Algorithm? (arXiv:2412.18138)](https://arxiv.org/abs/2412.18138).
- [Bias in the Tails (arXiv:2604.19984, EMNLP 2026)](https://arxiv.org/abs/2604.19984): đổi tên làm điểm từng người dao động dù chênh nhóm biến mất; [Can AI Judge You? (arXiv:2611.20140)](https://arxiv.org/abs/2611.20140): cách viết prompt có thể gây hiệu ứng lớn ngang thiên lệch; [Can LLMs Hire Fairly? (arXiv:2606.28978)](https://arxiv.org/abs/2606.28978): 14 LLM, hướng thiên lệch đổi theo thế hệ mô hình; [AgentFairBench (arXiv:2606.16723)](https://arxiv.org/abs/2606.16723): thước đo tỷ lệ lật khi đổi thuộc tính.
- Ustun, Spangher, Liu, [Actionable Recourse in Linear Classification (FAT* 2019, arXiv:1809.06514)](https://arxiv.org/abs/1809.06514).
- DSSG, [Fairness Tree và Aequitas](https://github.com/dssg/fairness_tutorial); Schönbrodt và cộng sự, [hoạt động lớp học về công bằng (Teaching Statistics 2026)](https://onlinelibrary.wiley.com/doi/10.1111/test.70016), web app [kiwi.schule/fairness](https://kiwi.schule/fairness/).
