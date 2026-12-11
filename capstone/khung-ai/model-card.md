# Model card · DriverFast v2

> Tài liệu kiểm định phục vụ bài lab, không phải quyết định phê duyệt triển khai. Tuấn biên soạn từ kết quả v2 của nhóm; tiêu chí DI >= 0.80 khớp mục 2 báo cáo Phần A của Tùng.
> Số liệu lấy từ `ket-qua/v2-mo-hinh.json` và `ket-qua/v2-cong-bang.md`. Chạy `python3 scripts/kiem_model_card.py`.

## 1. Chi tiết mô hình

- Tên, phiên bản, ngày: DriverFast v2; tài liệu cập nhật ngày 2026-12-11. Chưa có quyết định phê duyệt phát hành; metadata mô hình không ghi ngày huấn luyện.
- Chủ hệ thống (chức danh nghiệp vụ): Trưởng phòng Tuyển dụng tài xế
- Phân cấp theo hồ sơ tham chiếu của bài lab: tác động CAO trong danh mục; bậc EU CAO, mức Việt Nam THAP và cấp nội bộ CAP_3 (R3a;R3b;R2a). Đây là các trục phân loại khác nhau, không diễn giải mức THAP theo một trục thành rủi ro tuyển dụng thấp.
- Loại mô hình và đặc trưng dùng: Hồi quy logistic huấn luyện bằng gradient descent, cài bằng thư viện chuẩn Python. Bốn đầu vào: diem_bai_test, so_vi_pham, nam_kinh_nghiem, loai_xe. V2 bỏ giới tính, tuổi, hôn nhân, khu vực và thiết bị; không cân trọng số và không dùng ngưỡng riêng theo nhóm. Ngưỡng duyệt chung 0.50. Mã hóa kinh nghiệm có thêm cờ thiếu; đây là biến được sinh từ đầu vào, không phải cột dữ liệu độc lập.

## 2. Mục đích sử dụng

- Dùng cho: Thử nghiệm hỗ trợ nhân viên tuyển dụng xem xét hồ sơ tài xế trong bối cảnh CaseCo của bài lab; nhân viên chịu trách nhiệm quyết định cuối và xem xét lại hồ sơ bị từ chối. Chỉ đề xuất triển khai sau khi có kiểm định, đánh giá tác động và phê duyệt đầy đủ.
- Không được dùng cho: Tự động từ chối cuối cùng, đánh giá thưởng hay kỷ luật tài xế, suy ra năng lực lái xe an toàn chỉ từ nhãn tuyển dụng cũ, hoặc áp dụng ở quốc gia và quần thể chưa được kiểm định. Không dùng bản nháp này làm bằng chứng đã được phép triển khai.

## 3. Nhóm người được đánh giá

- 977 hồ sơ ứng viên tài xế giả lập trong du-lieu/ho-so-huan-luyen.csv. Đo riêng theo giới tính, tuổi dưới 50/từ 50 trở lên và khu vực NOI_THANH, NGOAI_THANH, TINH_LAN_CAN; bổ sung giao thoa giới × khu vực ở Phần B.
- Mẫu có 122 ứng viên nữ và 40 người từ 50 trở lên; số lượng nhỏ làm tăng độ bất định, không đại diện cho toàn bộ ứng viên ngoài bộ dữ liệu.

## 4. Chỉ số

- Chỉ số hiệu năng và chỉ số công bằng chính, ngưỡng chấp nhận: Độ chính xác ngoài fold 0.6919; tỷ lệ duyệt chung 0.5496 (977 hồ sơ). Chỉ số chính DI >= 0.80 theo từng thuộc tính, đồng bộ với mục 2 ngay-10/kiem-dinh.md: tuyển dụng tác động đến cơ hội việc làm và DI không phụ thuộc nhãn quyết định cũ có thể thiên lệch. Ngưỡng này không chứng minh tuân thủ pháp luật, không bảo đảm chất lượng từng quyết định và khác với ngưỡng duyệt hồ sơ 0.50.
- Báo đồng thời DP, EO, EODDS, PP và n để nhìn thấy đánh đổi. Hiệu năng và TPR/FPR/PPV đều so với nhãn tuyển dụng cũ, chưa phải năng lực hay an toàn thật.

## 5. Dữ liệu đánh giá

- Dùng 977 hồ sơ giả lập, kiểm định chéo 5 phần theo cột phan: mỗi hồ sơ được chấm bởi mô hình chưa thấy chính hồ sơ đó. ket-qua/v2-du-doan.csv lưu điểm và quyết định ngoài fold để tính fairness; đây không phải tập kiểm định ngoài hoàn toàn độc lập.
- Nhãn ket_qua là quyết định cũ của nhân viên tuyển dụng, có thể mang thiên lệch lịch sử và đo lường; không được diễn giải TPR, FPR, PPV như so với năng lực thật. Không chỉnh dữ liệu hoặc nhãn để đạt ngưỡng.

## 6. Dữ liệu huấn luyện

- Cùng nguồn du-lieu/ho-so-huan-luyen.csv. Mỗi fold huấn luyện trên bốn phần còn lại; mô hình lưu JSON được huấn luyện lại trên toàn bộ 977 hồ sơ để giải thích. Không dùng dự đoán của mô hình toàn bộ thay cho dự đoán ngoài fold khi báo cáo hiệu năng.
- Kinh nghiệm bỏ trống được mã hóa bằng giá trị số và cờ thiếu; thiếu khai báo không có nghĩa là không có kinh nghiệm. Phải rà cách thu thập, cho ứng viên bổ sung thông tin thật và đo ảnh hưởng của cờ thiếu theo nhóm.
- Cấu hình cuối: ngay-10/dac-trung-v2.txt; metadata ket-qua/v2-mo-hinh.json ghi trong_so_can_bang = null và nguong.nhom = null, nguong.mac_dinh = 0.5. Biện pháp đã dùng là bỏ biến, không phải cân trọng số hay ngưỡng nhóm.

## 7. Kết quả theo nhóm

| Nhóm | n | Tỷ lệ duyệt | TPR | Ghi chú |
|---|---|---|---|---|
| Nam | 855 | 0.56 | 0.74 | So với nhãn tuyển dụng lịch sử |
| Nữ | 122 | 0.51 | 0.62 | TPR thấp hơn nam khoảng 12 điểm phần trăm |
| 50 trở lên | 40 | 0.53 | 0.88 | Nhóm nhỏ; kết luận dè dặt |
| dưới 50 | 937 | 0.55 | 0.72 | So với nhãn tuyển dụng lịch sử |
| NGOAI_THANH | 358 | 0.55 | 0.71 | Không còn là đầu vào v2; vẫn dùng để kiểm định |
| NOI_THANH | 427 | 0.55 | 0.72 | Không còn là đầu vào v2; vẫn dùng để kiểm định |
| TINH_LAN_CAN | 192 | 0.55 | 0.79 | PPV 0.54 so với nhãn lịch sử |

Các hàng theo ba cách phân nhóm cùng mô tả 977 hồ sơ, không cộng n qua mọi hàng. Số làm tròn hai chữ số từ ket-qua/v2-cong-bang.md.

- Giới tính: DI 0.85 → 0.91; DP v2 0.05; EO 0.13 → 0.12; EODDS v2 0.12; PP 0.10 → 0.14.
- Nhóm tuổi: DI 0.78 → 0.95; DP v2 0.03; EO 0.03 → 0.16; EODDS v2 0.16; PP 0.04 → 0.01.
- Khu vực: DI 0.47 → 0.99; DP v2 0.01; EO 0.21 → 0.08; EODDS v2 0.08; PP 0.01 → 0.21.

DI của ba thuộc tính đạt tiêu chí đề xuất 0.80 trên mẫu này; không suy thành mọi định nghĩa công bằng đều đạt. Độ chính xác giảm từ 0.7083 xuống 0.6919, khoảng 1.64 điểm phần trăm. EO tuổi xấu đi rõ rệt, PP khu vực tăng mạnh; cần xem đồng thời giới hạn nhãn và độ bất định. Giao thoa Nữ × NOI_THANH có n=55, tỷ lệ duyệt 0.42, impact ratio 0.72 và KTC 95% [0.45, 1.06], chưa đủ bằng chứng kết luận bất lợi chắc chắn nhưng cũng không thể kết luận đạt. Nữ × TINH_LAN_CAN có n=19 (dưới 2%), tỷ lệ duyệt 0.58; script loại khỏi tỷ số và vẫn công khai ô này tại ket-qua/v2-giao-thoa.md.

## 8. Cân nhắc đạo đức

- Từ chối nhầm có thể tước cơ hội sinh kế; duyệt sai có thể tạo rủi ro vận hành. Nhãn tuyển dụng cũ chưa đo an toàn nên không dùng việc khớp nhãn để khẳng định mô hình giải quyết được hai tác hại này.
- Bỏ thuộc tính nhạy cảm không loại được proxy và dữ liệu thiếu có hệ thống. Giữ dữ liệu phục vụ kiểm định trong phạm vi cần thiết, phân quyền cho nhóm kiểm định và đầu mối bảo vệ dữ liệu; không suy đoán giới tính của người thiếu dữ liệu từ tên hay ảnh.
- Báo n và độ bất định, không giấu nhóm nhỏ hoặc chỉ công bố chỉ số đẹp nhất. Đóng góp tuyến tính ở thang log-odds là lời giải thích của mô hình dưới giả định đặc trưng độc lập, không phải kết luận nhân quả.

## 9. Khuyến cáo và giới hạn

- Chưa đủ bằng chứng để đề nghị triển khai tự động: đạt DI trên mẫu không giải quyết chênh TPR, PPV, nhãn thiên lệch hoặc đại diện nhóm nhỏ. Báo cáo Phần A đề xuất DUYET_CO_DIEU_KIEN cho thử nghiệm có nhân viên duyệt, kèm cải thiện nhãn, dữ liệu kinh nghiệm, kiểm định lại và khiếu nại. Chỉ triển khai sau khi đủ bằng chứng và được phê duyệt; không diễn giải checker hình thức đạt như phê duyệt sử dụng.
- Đề xuất cho chủ hệ thống: nhân viên duyệt cuối, kiểm định độc lập trước phát hành và khi thay đổi dữ liệu/đầu vào/ngưỡng, rà nhãn bằng tiêu chí năng lực có kiểm chứng, tạo kênh sửa dữ liệu và xem xét lại.
- Mô hình dùng toàn bộ dữ liệu để giải thích có thể cho quyết định khác mô hình từng fold; cần ghi rõ mô hình nào được giải thích. Phản thực là thay đổi trong mô hình, không cam kết ứng viên sẽ được tuyển và không cho phép sửa lịch sử vi phạm sai sự thật.
- Bộ dữ liệu nhỏ, giả lập, chưa chứng minh hiệu quả trên hồ sơ mới. Bất kỳ chính sách dùng thuộc tính nhóm khi ra quyết định đều cần đánh giá riêng trước khi áp dụng; tài liệu này không xác nhận tuân thủ pháp luật.

## 10. Tóm tắt cho ứng viên

CaseCo thử nghiệm công cụ hỗ trợ nhân viên xem xét hồ sơ ứng tuyển tài xế dựa trên bài kiểm tra, lịch sử vi phạm giao thông, kinh nghiệm lái xe và loại xe đăng ký. Kết quả tự động chưa phải quyết định cuối; nhân viên tuyển dụng có trách nhiệm kiểm tra hồ sơ và giải thích lý do cụ thể. Bạn có thể yêu cầu xem xét lại qua bộ phận tuyển dụng, đề nghị sửa thông tin sai hoặc bổ sung kinh nghiệm có bằng chứng. Công ty cần công bố kênh liên hệ và thời gian phản hồi trước khi đưa công cụ vào sử dụng; bản thử nghiệm hiện chưa cung cấp kênh thực tế đó. Kết quả thử nghiệm không phải cam kết bạn sẽ được tuyển hoặc đánh giá đầy đủ năng lực lái xe của bạn.
