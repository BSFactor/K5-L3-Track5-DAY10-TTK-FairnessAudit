<p align="center">
  <img src="docs/assets/hero.svg" alt="Công bằng, giải thích và minh bạch · Track 5 · Ngày 10" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-3%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%2010-667085?style=flat-square">
  <img alt="Checkpoint" src="https://img.shields.io/badge/Checkpoint%202-25%25-c2410c?style=flat-square">
</p>

<h3 align="center">Mô hình công bằng với ai,<br><em>theo thước đo nào, và giải thích được không?</em></h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe), mô hình DriverFast, 977 hồ sơ ứng tuyển trong [`du-lieu/`](du-lieu/) và mọi tài liệu ở đó là giả lập. [`du-lieu/tom-tat-cong-bang-giai-thich.md`](du-lieu/tom-tat-cong-bang-giai-thich.md) là diễn giải để dạy học, **không phải văn bản pháp luật và không phải tư vấn pháp lý**.

Ngày 9, Ủy ban Quản trị AI trả lại hồ sơ DriverFast v2 vì thiếu kiểm định độc lập. Hôm nay nhóm **là Nhóm Kiểm định**. Nhóm soát **biến đại diện** trong mười đặc trưng đề xuất, **tính tay** hai thước đo công bằng trên 20 ứng viên, viết **thư từ chối** từ một giải thích SHAP, rồi kiểm định mô hình thật trên 977 hồ sơ: đo công bằng theo giới tính, tuổi, khu vực; chọn chỉ số và ngưỡng; **giảm thiểu**; giải thích một quyết định; viết **model card**. Cuối buổi là **Checkpoint 2**: nộp Khung quản trị AI v1.

**Hình thức:** ba chu trình, Lab 10 và Checkpoint 2 làm theo nhóm. Mỗi chu trình có ba vai, **đổi sau mỗi chu trình**: Người gõ, Người đọc, Người chạy. Phiếu ra lớp làm một mình.

**Dành cho ai:** chỉ cần Python 3.9 trở lên, **không cần cài thư viện**: mô hình, chỉ số công bằng và SHAP đều viết bằng thư viện chuẩn để đọc được từng dòng. Mở [`docs/lab/huong-dan-hoc-vien-ngay-10.html`](docs/lab/huong-dan-hoc-vien-ngay-10.html) bằng trình duyệt để xem việc từng phần. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- nhận ra bốn nguồn **thiên lệch** và tìm **biến đại diện** bằng Cramér’s V;
- tính và đọc **tỷ lệ duyệt ngang nhau, tỷ số bốn phần năm, cơ hội ngang nhau, dự đoán ngang nhau**, và giải thích vì sao chúng không thể cùng đạt;
- chọn chỉ số công bằng và ngưỡng cho một quyết định cụ thể, rồi **giảm thiểu** và ghi đánh đổi;
- đọc giải thích **toàn cục, cục bộ (SHAP), phản thực**, viết thư từ chối bằng lời thường;
- viết **model card** và nộp **Khung quản trị AI v1** cho Checkpoint 2.

## Trước buổi học

1. Fork repo theo [hướng dẫn nộp bài](SUBMISSION.md), clone fork của nhóm về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã chạy được các script và huấn luyện thử được mô hình (khoảng 10 giây).

2. Đọc [`du-lieu/tom-tat-cong-bang-giai-thich.md`](du-lieu/tom-tat-cong-bang-giai-thich.md) (khoảng 15 phút).
3. **Checkpoint 2 là hôm nay.** Chép vào fork này bản của nhóm từ fork Ngày 9: `so-dang-ky-ai.csv`, `chinh-sach-ai.md`, `danh-gia-tac-dong.md` (vào `capstone/khung-ai/`) và `capstone/van-hanh/charter-v0.md`. Xem [`capstone/khung-ai/README.md`](capstone/khung-ai/README.md).

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

## Lịch buổi học (3 giờ)

```mermaid
flowchart LR
    M["0:00 Mở đầu<br/>COMPAS"] --> C1["0:10 Chu trình 1<br/>thiên lệch, biến đại diện"]
    C1 --> C2["0:30 Chu trình 2<br/>đo công bằng"]
    C2 --> C3["0:50 Chu trình 3<br/>giải thích, model card"]
    C3 --> L["1:20 Lab 10<br/>kiểm định DriverFast"]
    L --> K["2:10 Checkpoint 2<br/>Khung quản trị AI v1"]
    K --> B["2:45 Bàn giao<br/>phiếu ra lớp"]
```

| Giờ | Phần | Nhóm làm ra |
|---|---|---|
| 0:00–0:10 | Mở đầu: COMPAS. Hai bên cùng tính đúng mà kết luận ngược nhau. Bình chọn: “Bỏ cột nhạy cảm là mô hình công bằng” | Câu trả lời để so lúc cuối giờ |
| 0:10–0:30 | Chu trình 1 · Thiên lệch và biến đại diện: mười đặc trưng đề xuất cho DriverFast | [`ngay-10/bien-dai-dien.csv`](ngay-10/bien-dai-dien.csv) |
| 0:30–0:50 | Chu trình 2 · Đo công bằng: tính tay trên 20 ứng viên | [`ngay-10/tinh-tay.md`](ngay-10/tinh-tay.md) |
| 0:50–1:10 | Chu trình 3 · Giải thích và minh bạch: thư từ chối cho hồ sơ H01232 | [`ngay-10/thu-tu-choi.md`](ngay-10/thu-tu-choi.md) |
| 1:10–1:20 | Nghỉ | |
| 1:20–2:10 | **Lab 10 · Phần A · Kiểm định công bằng DriverFast** (sáu bước, bảng dưới); nhóm xong sớm sang Phần B | [`ngay-10/kiem-dinh.md`](ngay-10/kiem-dinh.md), [`capstone/khung-ai/model-card.md`](capstone/khung-ai/model-card.md) |
| 2:10–2:45 | **Checkpoint 2**: hoàn tất model card, phiếu tự kiểm, mục Ngày 10 của Charter; một nhóm trình bày 5 phút | [`capstone/checkpoint-2.md`](capstone/checkpoint-2.md) |
| 2:45–3:00 | Bàn giao: bình chọn lại, phiếu ra lớp | Phiếu giấy |

## Lab 10 · Kiểm định công bằng DriverFast (một bài, 100 điểm)

Lab 10 có hai phần, chấm chung một thang 100: **Phần A** (60 điểm, 50 phút trên lớp, bảng dưới) và **Phần B** (40 điểm, [kiểm định nâng cao](ngay-10/lab-10-phan-b/README.md)). Nhóm xong Phần A sớm bắt đầu Phần B ngay trên lớp; còn lại làm sau buổi học, nộp cùng hạn Checkpoint 2 (23:59).

### Phần A (50 phút)

Dữ liệu: [`du-lieu/ho-so-huan-luyen.csv`](du-lieu/ho-so-huan-luyen.csv), 977 hồ sơ; nhãn `ket_qua` là **quyết định cũ của nhân viên tuyển dụng**. Mô hình là hồi quy logistic, đánh giá bằng kiểm định chéo 5 phần: mỗi hồ sơ được chấm bởi mô hình chưa thấy nó.

| Giờ | Bước | Lệnh | Điền |
|---|---|---|---|
| 0–6′ | 1 · Mô hình gốc | `python3 scripts/huan_luyen.py --ten v1 --cau-hinh du-lieu/driverfast-v1.txt` rồi `python3 scripts/do_cong_bang.py --ten v1` | `kiem-dinh.md` mục 1 |
| 6–14′ | 2 · Chọn chỉ số và ngưỡng | đọc `ket-qua/v1-cong-bang.md` | mục 2 |
| 14–30′ | 3 · Giảm thiểu | sửa `ngay-10/dac-trung-v2.txt`, `python3 scripts/huan_luyen.py --ten v2 --cau-hinh ngay-10/dac-trung-v2.txt [--trong-so ...] [--nguong ...]`, rồi `python3 scripts/do_cong_bang.py --ten v2 --so-sanh v1` | mục 3 |
| 30–38′ | 4 · Giải thích | `python3 scripts/giai_thich.py --ten v2 --ho-so H.....` | mục 4 |
| 38–46′ | 5 · Model card, đề xuất | đọc `ket-qua/v2-*` | `capstone/khung-ai/model-card.md`, mục 5 |
| 46–50′ | 6 · Ghi chép và tự kiểm | `python3 -m labkit` | `ngay-10/lab-10.md` |

Ba cách giảm thiểu: **bỏ biến** (sửa file đặc trưng), **cân lại trọng số** (`--trong-so gioi_tinh`, `nhom_tuoi` hoặc `khu_vuc`), **ngưỡng riêng theo nhóm** (`--nguong khu_vuc:TINH_LAN_CAN=0.40`). Mỗi lần huấn luyện mất khoảng 10 giây; đặt tên khác (`--ten thu1`) để thử mà không ghi đè v2.

`python3 scripts/kiem_kiem_dinh.py` **đối chiếu mọi con số nhóm ghi với `ket-qua/`**. Chọn chỉ số nào, ngưỡng bao nhiêu, đề xuất gì là phán đoán của nhóm; giảng viên chấm như một Ủy ban đọc báo cáo kiểm định.

### Phần B (~110 phút, nộp trước 23:59)

Bảy mục trong [`ngay-10/lab-10-phan-b/`](ngay-10/lab-10-phan-b/README.md): thẻ vai, giao thoa giới × khu vực (NYC Local Law 144), Rashomon, đường khiếu nại, thiếu nhân khẩu học, bắt lỗi báo cáo kiểm định “đẹp” của nhà cung cấp, kiểm định một LLM lọc CV. Cần `ket-qua/v1-*` và `ket-qua/v2-*` của Phần A. Trả lời vào `ngay-10/lab-10-phan-b/tra-loi.md`.

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Bỏ cột nhạy cảm không làm mô hình công bằng.** Đo trên kết quả, theo từng nhóm, rồi mới kết luận.
> - **Chọn chỉ số trước khi nhìn số**, và giải thích vì sao. Các chỉ số mâu thuẫn nhau; chọn chỉ số đẹp nhất sau khi xem kết quả là gian lận.
> - **Nhãn là quyết định cũ.** Độ chính xác cao có thể chỉ có nghĩa là lặp lại thiên lệch cũ giỏi hơn.
> - **Ghi n cạnh mọi tỷ lệ.** Nhóm dưới 50 người thì kết luận dè dặt.
> - **Thư từ chối viết cho người**, không cho máy. Lý do không viết được vào thư là dấu hiệu đặc trưng không nên dùng.
> - Không sửa `du-lieu/` và `scripts/`. Đây không phải tư vấn pháp lý.

## Chấm điểm

- **Lab 10 (nhóm, 100 điểm):** Phần A 60 (ba chu trình 15 · Mô hình gốc và chọn chỉ số 10 · Giảm thiểu 20 · Giải thích 5 · Đề xuất cho Ủy ban 5 · Ghi chép 5) · Phần B 40 (thẻ vai 2 · giao thoa 6 · Rashomon 6 · khiếu nại 6 · thiếu nhân khẩu 4 · fairness theatre 8 · kiểm định LLM 8).
- **Checkpoint 2 (nhóm, 25% điểm khóa học):** Khung quản trị AI v1. Chấm trong 48 giờ.
- **Phiếu ra lớp (cá nhân, trên giấy):** một câu, 0/1/2.
- **Sau buổi (cá nhân, LMS):** [handout 25](docs/handouts/25-phieu-ra-lop-va-bai-ve-nha.md).

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**.

## Nộp bài

Nhóm làm trên **một fork chung** (tên theo mẫu `K5-L3-Track5-DAY10-TenNhom-FairnessAudit`), đẩy lên nhánh `main`, mỗi thành viên nộp **link fork** trên LMS. Trước khi đẩy:

```bash
python3 -m labkit                  # mốc cuối Lab 10
python3 -m labkit --checkpoint-2   # toàn bộ gói Checkpoint 2
```

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn  SUBMISSION.md      cách nộp và tự kiểm
TEAM.md              phân công, vai từng chu trình CHECKPOINTS.md     đầu ra từng chặng
RULES.md             quy định khi làm bài          check_setup.py     kiểm tra môi trường
docs/lab/            hướng dẫn học viên và đồng hồ Lab 10 (mở bằng trình duyệt)
docs/handouts/       hướng dẫn Lab 10, phiếu ra lớp và bài về nhà
du-lieu/             977 hồ sơ, 10 đặc trưng đề xuất, 20 ứng viên, giải thích H01232, bản tóm tắt
ngay-10/             bien-dai-dien.csv, tinh-tay.md, thu-tu-choi.md, dac-trung-v2.txt, kiem-dinh.md, lab-10.md
                     lab-10-phan-b/: đề, báo cáo nhà cung cấp và tờ trả lời Phần B
capstone/            checkpoint-2.md · khung-ai/ (danh mục, xếp loại, sổ đăng ký, chính sách, đánh giá tác động, model card) · van-hanh/charter-v0.md
scripts/             huan_luyen.py · do_cong_bang.py · giai_thich.py · kiem_*.py (soát bài)
labkit/              python3 -m labkit [--capstone | --checkpoint-2]
ket-qua/             dự đoán, mô hình, báo cáo công bằng do script ghi ra (đẩy cả v1 và v2)
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `python3: command not found` | Windows dùng `python` hoặc `py` | chạy `py check_setup.py` |
| Chữ Việt in ra lỗi trên Windows | console không dùng UTF-8 | `$env:PYTHONUTF8 = "1"` |
| `“...” không phải cột dùng được` | gõ sai tên cột trong file đặc trưng | chép đúng tên ở dòng chú thích đầu `dac-trung-v2.txt` |
| `chưa có ket-qua/v2-du-doan.csv` | chưa huấn luyện v2 | chạy bước 3 của Lab |
| `con số ... không khớp` | chép số từ lần chạy cũ, hay số của chỉ số khác | chạy lại `do_cong_bang.py --ten v2 --so-sanh v1`, chép từ bảng mới |
| `ngay-10/dac-trung-v2.txt khác với đặc trưng của ket-qua/v2` | sửa file mà chưa huấn luyện lại | chạy lại lệnh huấn luyện v2 |
| `... không bị v2 từ chối` | chọn hồ sơ được duyệt | lấy mã có `duyet` là `0` trong `ket-qua/v2-du-doan.csv` |
| Huấn luyện chạy lâu | máy yếu | chờ đến 30 giây; đừng ngắt giữa chừng |

</details>

## Ghi công

ProPublica, Machine Bias (2016). Massachusetts Attorney General, dàn xếp với Earnest Operations (7/2025). NYDFS, Report on Apple Card Investigation (3/2021). Kleinberg, Mullainathan, Raghavan (2016); Chouldechova (2017); Kamiran và Calders (2012); Lundberg và Lee (2017); Ribeiro, Singh, Guestrin (2016); Wachter, Mittelstadt, Russell (2017); Mitchell và cộng sự (2019). Uniform Guidelines on Employee Selection Procedures (1978). Bộ luật Lao động 2019. Luật Trí tuệ nhân tạo 134/2025/QH15. Quy định (EU) 2024/1689, sửa bởi Quy định (EU) 2026/1744. Diễn giải ngắn, không chép nguyên văn; đây không phải tư vấn pháp lý. VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor), chọn **Track 5**, rồi **L3 · Day10**. Form không yêu cầu email, họ tên hoặc MSSV.
