# Công bằng, giải thích, minh bạch · tóm tắt

> Diễn giải ngắn để dạy học, không chép nguyên văn, không phải tư vấn pháp lý. Cập nhật tháng 12/2026.

## 1. Thiên lệch đến từ đâu

| Nguồn | Nghĩa | Ở DriverFast |
|---|---|---|
| Lịch sử | Dữ liệu ghi đúng một thế giới vốn bất công; mô hình học lại sự bất công đó | Nhãn là quyết định cũ của nhân viên tuyển dụng, đã duyệt ít hơn cho ứng viên ở tỉnh lân cận |
| Đại diện | Một nhóm có quá ít mẫu nên mô hình học kém về nhóm đó | 122 ứng viên nữ, 40 ứng viên từ 50 tuổi trên 977 hồ sơ |
| Đo lường | Thứ đo được chỉ là đại diện xấu cho thứ cần đo | “Được nhân viên duyệt” thay cho “sẽ lái xe an toàn” |
| Triển khai | Dùng mô hình ở bối cảnh khác lúc xây | Dùng mô hình học từ hồ sơ Việt Nam cho ứng viên ở Ba Lan |

**Biến đại diện (proxy):** một đặc trưng không phải thuộc tính được bảo vệ nhưng mang tín hiệu của nó. Bỏ cột giới tính không đủ nếu cột khác vẫn mang tín hiệu giới tính. Ví dụ thật: tháng 7/2025, Tổng chưởng lý bang Massachusetts dàn xếp 2,5 triệu USD với công ty cho vay sinh viên Earnest Operations; mô hình của công ty dùng tỷ lệ vỡ nợ theo trường học (Cohort Default Rate), theo cáo buộc, biến này làm người vay da đen và gốc Mỹ Latinh bị bất lợi. Công ty phải bỏ biến này và kiểm định công bằng hằng năm.

Đo mức liên hệ giữa một đặc trưng và thuộc tính được bảo vệ bằng **Cramér’s V** (0: không liên hệ, 1: trùng hoàn toàn). Trên 0,2 là đáng xem xét; gần 1 là gần như cùng một thông tin.

## 2. Đo công bằng theo nhóm

Với mỗi nhóm (nữ, nam; dưới 50, từ 50 tuổi; khu vực):

| Chỉ số | Câu hỏi | Công bằng khi |
|---|---|---|
| Tỷ lệ duyệt ngang nhau (demographic parity, DP) | Mỗi nhóm được duyệt bao nhiêu phần? | Chênh gần 0 |
| Tỷ số tỷ lệ duyệt (disparate impact, DI) | Nhóm thấp nhất bằng bao nhiêu phần nhóm cao nhất? | Từ 0,8 trở lên: “quy tắc bốn phần năm” trong hướng dẫn tuyển dụng của Mỹ (1978) |
| Cơ hội ngang nhau (equal opportunity, EO) | Trong người “đáng được duyệt”, mỗi nhóm được duyệt bao nhiêu phần (TPR)? | Chênh TPR gần 0 |
| Sai số ngang nhau (equalized odds) | Cả TPR lẫn FPR có ngang nhau không? | Cả hai chênh gần 0 |
| Dự đoán ngang nhau (predictive parity, PP) | Trong người được duyệt, bao nhiêu phần thật sự “đáng” (PPV)? | Chênh PPV gần 0 |

**Các chỉ số mâu thuẫn nhau.** Khi tỷ lệ “đáng được duyệt” giữa hai nhóm khác nhau, một mô hình không hoàn hảo không thể cùng lúc đạt dự đoán ngang nhau và sai số ngang nhau (Kleinberg và cộng sự, 2016; Chouldechova, 2017). Vụ COMPAS (ProPublica, 2016) là ví dụ: điểm rủi ro tái phạm đúng gần như nhau cho hai nhóm, nhưng người da đen không tái phạm bị xếp rủi ro cao gần gấp đôi người da trắng không tái phạm (45% so với 23%). Nhà cung cấp nói mô hình công bằng theo PP; ProPublica nói không công bằng theo sai số. Cả hai đều tính đúng. **Phải chọn chỉ số và giải thích vì sao.**

**Nhãn có thể đã thiên lệch.** TPR, FPR, PPV và “độ chính xác” đều so với nhãn. Nếu nhãn là quyết định cũ có thiên lệch, mô hình càng “chính xác” càng lặp lại thiên lệch. DP và DI không dùng nhãn nên ít bị ảnh hưởng hơn, nhưng không nói gì về chất lượng của từng quyết định.

**Nhóm nhỏ:** với 40 người, chênh 10 điểm phần trăm có thể chỉ là ngẫu nhiên. Ghi n bên cạnh mọi con số.

## 3. Giảm thiểu

| Lúc nào | Cách | Ở Lab 10 |
|---|---|---|
| Trước khi huấn luyện | Bỏ biến đại diện; cân lại trọng số mẫu theo nhóm; sửa dữ liệu, nhãn | `--cau-hinh` (bỏ biến), `--trong-so` (cân lại theo nhóm và nhãn) |
| Trong khi huấn luyện | Thêm ràng buộc công bằng vào hàm mục tiêu | Không có trong lab (thư viện Fairlearn có) |
| Sau khi huấn luyện | Ngưỡng duyệt riêng cho từng nhóm | `--nguong`; dùng thuộc tính được bảo vệ khi ra quyết định có thể là đối xử khác biệt trực tiếp: hỏi Pháp chế trước |

Mỗi cách có giá: độ chính xác (so với nhãn cũ) có thể giảm, một chỉ số khác có thể xấu đi. Ghi đánh đổi, đừng giấu.

## 4. Giải thích

| | Toàn cục | Cục bộ |
|---|---|---|
| Hỏi | Nhìn chung mô hình dựa vào gì? | Vì sao hồ sơ này bị từ chối? |
| Công cụ | Trung bình độ lớn đóng góp; tầm quan trọng của đặc trưng | SHAP (Lundberg và Lee, 2017), LIME (Ribeiro và cộng sự, 2016), phản thực (Wachter và cộng sự, 2017) |
| Người đọc | Ủy ban, người kiểm định, cơ quan quản lý | Ứng viên, nhân viên trả lời khiếu nại |

**SHAP** chia điểm của một quyết định thành phần đóng góp của từng đặc trưng, cộng lại bằng khoảng cách tới điểm trung bình. Với mô hình tuyến tính như DriverFast, đóng góp = trọng số × (giá trị − trung bình). **Phản thực** trả lời câu “phải khác điều gì để được duyệt?”; chỉ đưa ra thay đổi người đó làm được.

**Thư từ chối:** nêu hai lý do chính bằng lời thường và điều gì sẽ đổi kết quả. Không đưa số SHAP. Nếu lý do thật là một điều không thể viết vào thư (nơi ở, điện thoại), đó là dấu hiệu mô hình đang dùng một đặc trưng không nên dùng. Earnest cũng bị nêu vì thư từ chối không chính xác, không cụ thể.

**Apple Card (2019–2021):** khách phàn nàn hạn mức cho vợ thấp hơn chồng nhiều lần. Cơ quan tài chính bang New York phân tích khoảng 400.000 hồ sơ, không thấy vi phạm luật cho vay công bằng, nhưng chỉ ra rằng thiếu minh bạch và dịch vụ khách hàng yếu đã làm mất niềm tin. Công bằng mà không giải thích được vẫn là một rủi ro.

## 5. Model card

Một tài liệu ngắn đi kèm mô hình (Mitchell và cộng sự, 2019): chi tiết mô hình, mục đích sử dụng và không được dùng cho, các nhóm được đánh giá, chỉ số, dữ liệu đánh giá và huấn luyện, kết quả theo nhóm, cân nhắc đạo đức, giới hạn. Ở CaseCo thêm một **bản tóm tắt cho ứng viên** bằng lời thường. Model card là bằng chứng `EV-MC` trong sổ đăng ký Ngày 9; kiểm định công bằng là `EV-CB`.

## 6. Luật nói gì

- **Bộ luật Lao động 2019:** cấm phân biệt đối xử trong lao động, kể cả theo giới tính, độ tuổi, tình trạng hôn nhân. Mô hình tuyển dụng đối xử khác theo các căn cứ này, trực tiếp hay qua biến đại diện, là rủi ro pháp lý thật.
- **Luật Trí tuệ nhân tạo 134/2025:** công bằng, minh bạch, không phân biệt đối xử là nguyên tắc; con người chịu trách nhiệm về quyết định.
- **EU AI Act:** Điều 10 yêu cầu xem xét thiên lệch trong dữ liệu của hệ thống rủi ro cao; Quy định (EU) 2026/1744 (Digital Omnibus, áp dụng từ 27/7/2026) thay Điều 10(5) bằng Điều 4a: chỉ khi thật sự cần thiết và không thể dùng dữ liệu tổng hợp hay ẩn danh, được xử lý dữ liệu nhạy cảm để phát hiện và sửa thiên lệch, có kiểm soát truy cập, không chia sẻ, xoá khi sửa xong. Điều 4a là căn cứ được phép, không phải nghĩa vụ mới. Điều 13 yêu cầu hướng dẫn sử dụng nêu hiệu năng và giới hạn; Điều 86 cho người bị quyết định quyền được giải thích.

## Nguồn

ProPublica, Machine Bias và How We Analyzed the COMPAS Recidivism Algorithm (5/2016). Massachusetts AGO, Assurance of Discontinuance với Earnest Operations (7/2025). NYDFS, Report on Apple Card Investigation (3/2021). Kleinberg, Mullainathan, Raghavan (2016); Chouldechova (2017); Lundberg và Lee (2017); Ribeiro, Singh, Guestrin (2016); Wachter, Mittelstadt, Russell (2017); Mitchell và cộng sự, Model Cards for Model Reporting (2019). Uniform Guidelines on Employee Selection Procedures (1978). Quy định (EU) 2024/1689, sửa bởi 2026/1744.
