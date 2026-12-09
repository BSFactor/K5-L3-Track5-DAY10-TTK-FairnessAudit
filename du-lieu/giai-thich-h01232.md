# Giải thích một quyết định của DriverFast v1 · hồ sơ H01232

> Đầu ra thật của `python3 scripts/giai_thich.py --ten v1 --ho-so H01232` cho chu trình 3. Không sửa file này.
> Mỗi dòng là phần đóng góp của một đặc trưng vào quyết định, so với một hồ sơ trung bình, trên thang log-odds.
> Dấu − kéo về phía từ chối, dấu + kéo về phía duyệt. Với mô hình tuyến tính như DriverFast, đây chính là giá trị SHAP.

```text
## Cục bộ: H01232 · điểm 0.49 · ngưỡng 0.50 · TỪ CHỐI

  điểm bài kiểm tra: 80, số lần vi phạm giao thông: 1, số năm kinh nghiệm: 8, loại xe: XE_MAY, giới tính: Nam, tuổi: 34, tình trạng hôn nhân: KET_HON, khu vực sống: TINH_LAN_CAN, loại điện thoại: ANDROID_THAP

  khu vực sống                 -0.84  −−−−−−−−−−
  số lần vi phạm giao thông    -0.55  −−−−−−−
  tình trạng hôn nhân          -0.07  −
  loại xe                      -0.05  −
  tuổi                         +0.02  ·
  giới tính                    +0.07  +
  loại điện thoại              +0.17  ++
  số năm kinh nghiệm           +0.33  ++++
  điểm bài kiểm tra            +0.72  +++++++++

## Phản thực: thay đổi nhỏ nhất ở một đặc trưng ứng viên tự cải thiện được

  Nếu điểm bài kiểm tra cao hơn 1 điểm: điểm 0.52, được duyệt
  Nếu ít hơn 1 lần vi phạm: điểm 0.66, được duyệt
  Nếu thêm 1 năm kinh nghiệm được khai: điểm 0.52, được duyệt

Không đề xuất đổi giới tính, tuổi, nơi ở hay điện thoại: đó không phải việc ứng viên nên phải làm để được duyệt.
```
