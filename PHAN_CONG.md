# Phương án phân công tối ưu (Song song tối đa) · Nhóm TTK · Ngày 10 & Checkpoint 2

> **Nhóm:** TTK · **Lớp:** L3 Track 5  
> **Mục tiêu:** Hoàn thành toàn bộ Ngày 10 (3 Chu trình, Lab 10 Phần A 60đ + Phần B 40đ) và Checkpoint 2 (25% điểm khóa học) với mức độ **làm việc song song tối đa**, **0 xung đột Git**, và **tuân thủ tuyệt đối mọi ràng buộc chấm điểm** trong `CHECKPOINTS.md`, `README.md`, `RUBRIC.md`, `SUBMISSION.md`, `TEAM.md` và `RULES.md`.

---

## 1. Thành viên, vai trò chủ lực và cân bằng tải

| Thành viên | GitHub | Vai trò cốt lõi (DRI) | Phụ trách chính | Trọng số ước lượng |
|---|---|---|---|---|
| **Nguyễn Văn Tùng** | `Nguyenvantung04` | **Chủ luồng kiểm định (Phần A Lead) & Trọn gói Di sản Ngày 2–9** | **Toàn bộ kết quả các buổi lab trước (Ngày 2–9):** chép & rà soát `so-dang-ky-ai.csv`, `chinh-sach-ai.md`, `danh-gia-tac-dong.md`, DPIA (Ngày 6), `charter-v0.md` (mục Ngày 2–9); `capstone/checkpoint-2.md` (bảng bằng chứng, soát chéo A10, điểm yếu nhất); `ngay-10/kiem-dinh.md` (Mục 1–5); Phần B Mục 3 (Khiếu nại · 6đ); dự bị trình bày 5 phút | Lab 10: ~45đ (A) + 6đ (B) · CP2: Trọn bộ Ngày 2–9 + `checkpoint-2.md` |
| **Phạm Quang Tuấn** | `phamtuan2xx3-alt` | **Model Card, Chính sách Ngày 10 & Phần B độc lập** | `capstone/khung-ai/model-card.md` (đủ 10 mục), Charter mục Ngày 10, Phần B Mục 0 (gõ sau khi cả nhóm chốt · 2đ), Mục 5 (Fairness theatre · 8đ), Mục 6 (Kiểm định LLM · 8đ), Mục 4 (Thiếu nhân khẩu · 4đ), **trình bày chính 5 phút** | Lab 10: 22đ (B) · CP2: Model card (25% CP2) + Charter Ngày 10 + Trình bày |
| **Nguyễn Nam Khánh** | `BSFactor` | **Runner, Chủ `ket-qua/` & Tích hợp Repo** | Chạy toàn bộ script (`huan_luyen`, `do_cong_bang`, `giai_thich`, 5 script Phần B), quản lý `dac-trung-v2.txt` & `ket-qua/` (v1, v2, 7 JSON Phần B), `ngay-10/lab-10.md` (5đ), Phần B Mục 1 (Giao thoa · 6đ) & Mục 2 (Rashomon · 6đ), tích hợp Đợt 2 `tra-loi.md`, quản trị `TEAM.md`, chạy `labkit` & QA cuối | Lab 10: 5đ (A) + 12đ (B) + toàn bộ pipeline thực thi · CP2: `labkit --checkpoint-2` & QA |

> [!IMPORTANT]
> **Chuẩn duy nhất (Single Source of Truth) cho soát chéo DriverFast (A10)** — trích nguyên văn từ bản tham khảo của lớp (`capstone/khung-ai/danh-muc-ai.csv` và `xep-loai-rui-ro.csv`, **không sửa ngược 2 file tham khảo này**):
> - **Chủ hệ thống:** `Trưởng phòng Tuyển dụng tài xế` *(chức danh nghiệp vụ — tuyệt đối không ghi IT / Data Engineering / nhóm xây mô hình)*
> - **Mức rủi ro:** Bậc EU: `CAO` (Phụ lục III điểm 4(a)) · Mức VN: `THAP` (không thuộc QĐ 33/2026) · Cấp nội bộ: lấy thống nhất từ `so-dang-ky-ai.csv` Ngày 9.
> - **5 file phải khớp A10:** `danh-muc-ai.csv`, `xep-loai-rui-ro.csv`, `so-dang-ky-ai.csv`, `danh-gia-tac-dong.md`, `model-card.md`.

### Bảng xoay vai đề xuất để điền vào `TEAM.md`

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Biến đại diện (`bien-dai-dien.csv`) | Nguyễn Văn Tùng | Phạm Quang Tuấn | Nguyễn Nam Khánh |
| Chu trình 2 · Đo công bằng (`tinh-tay.md`) | Phạm Quang Tuấn | Nguyễn Nam Khánh | Nguyễn Văn Tùng |
| Chu trình 3 · Thư từ chối (`thu-tu-choi.md`) | Nguyễn Nam Khánh | Nguyễn Văn Tùng | Phạm Quang Tuấn |
| Lab 10 | Nguyễn Văn Tùng | Phạm Quang Tuấn | Nguyễn Nam Khánh |
| Checkpoint 2 · người trình bày nếu được gọi | **Chính:** Phạm Quang Tuấn | **Dự bị:** Nguyễn Văn Tùng | **Hỗ trợ demo/file:** Nguyễn Nam Khánh |

> [!NOTE]
> **Lưu ý bảo mật `TEAM.md`:** `TEAM.md` quy định *"Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV"*. Nếu repo fork để **Public**, cần xóa cột Họ tên và MSSV (chỉ giữ tên GitHub). Đừng quên điền dòng **Nhóm đọc chéo Checkpoint 2**, cột **Phân công**, và mục **`## INDIVIDUAL`** (mỗi bạn tự điền khối `### @ten-github`).

---

## 2. Đồ thị phụ thuộc (Dependency Graph) & Đường găng

### Phân loại 4 nhóm phụ thuộc để song song hóa tối đa

1. **Nhóm 0 — Độc lập hoàn toàn (KHÔNG cần `v1`/`v2` → Làm song song TRƯỚC buổi học):**
   - `check_setup.py`, đọc `du-lieu/tom-tat-cong-bang-giai-thich.md` và tư liệu 3 Chu trình *(chỉ đọc, chưa commit file chu trình)*.
   - Chép bộ Ngày 6–9 (`so-dang-ky-ai.csv`, `chinh-sach-ai.md`, `danh-gia-tac-dong.md`, DPIA) và Charter Ngày 2–9.
   - Dựng khung `TEAM.md` (1 commit duy nhất), nháp `checkpoint-2.md` (5/7 dòng bằng chứng đầu + 4/5 cột soát chéo A10).
   - **Chốt & commit Mục 2 của `kiem-dinh.md`** (chọn chỉ số chính & ngưỡng theo bản chất bài toán DriverFast **TRƯỚC khi nhìn số `v1`** — tạo dấu thời gian commit làm bằng chứng vững chắc nhất).
   - **Chốt & commit Phần B Mục 0 (Thẻ vai)** → ngay sau đó chạy `kiem_dinh_llm.py` (`llm-kiem-dinh.json`) và làm xong hoàn toàn **Phần B Mục 5 (Fairness theatre · 8đ)** + **Mục 6 (Kiểm định LLM · 8đ)**.
   - Soạn trước `model-card.md` các mục không cần số `v2` (Mục 1–3, 5–6, 8–9) + khung Charter Ngày 10.
   - 👉 **Hiệu quả:** Hoàn thành trước buổi học **16/40 điểm Phần B** và **~60% khối lượng Checkpoint 2**!

2. **Nhóm 1 — Trong lớp, giữ đúng xoay vai (0:10–1:10):**
   - Chu trình 1 (`bien-dai-dien.csv`), Chu trình 2 (`tinh-tay.md`), Chu trình 3 (`thu-tu-choi.md`).
   - **Không làm trước/chia lẻ trước buổi** để giữ đúng ràng buộc xoay vai trong `TEAM.md` và đảm bảo cả 3 nắm chắc cơ sở chọn đặc trưng cho `v2` (từ CT1) và kỹ thuật viết thư từ chối (từ CT3).
   - Chỉ tận dụng **thời gian dư sau khi `kiem_*.py` của chu trình đó hết `✗`** để hoàn thiện các mục nháp song song khác.

3. **Nhóm 2 — Đường găng (Critical Path) của Lab 10 Phần A (1:20–2:10):**
   - `Mục 2 (đã commit trước)` → `Chạy v1` → `Điền Mục 1` → `Thử thu* & chốt dac-trung-v2.txt` → `Chạy v2 + so sánh v1` → **(Tách 3 luồng song song: Mục 3–4–5 | Model Card Mục 7 & 10 | `giai_thich.py` + `lab-10.md`)** → `python3 -m labkit` (`Sẵn sàng nộp`).

4. **Nhóm 3 — Cần `v2` bản cuối (Chạy song song sau 2:10 → 23:59):**
   - 4 script Phần B (`giao_thoa.py` v1/v2, `rashomon.py` với `dac-trung-v2.txt` bản cuối, `khieu_nai.py` v1/v2, `thieu_nhan_khau.py` v2) → đủ **7 file JSON Phần B**.
   - 3 người song song viết diễn giải: Khánh (Mục 1, 2), Tùng (Mục 3), Tuấn (Mục 4) → Khánh ghép 1 lần vào `tra-loi.md`.

```mermaid
flowchart TD
    subgraph P0["GIAI ĐOẠN 0: TRƯỚC BUỔI HỌC (3 luồng song song hoàn toàn)"]
        S0_ALL["Cả nhóm 15': check_setup.py<br/>Chốt Mục 2 kiem-dinh & Mục 0 Phần B"]
        S0_T["Tùng: Commit Mục 2 kiem-dinh.md<br/>Trọn gói Ngày 2–9 (Ngày 9, DPIA, Charter 2–9)<br/>Nháp checkpoint-2.md + Chốt chuẩn A10"]
        S0_TU["Tuấn: Commit B0 Thẻ vai<br/>Làm B5 Theatre + B6 LLM<br/>Nháp model-card M1–3,5–6,8–9 + khung Charter 10"]
        S0_K["Khánh: Khung TEAM.md 1 commit<br/>Kiểm môi trường & script<br/>Chạy kiem_dinh_llm.py sau B0"]
        S0_ALL --> S0_T
        S0_ALL --> S0_TU
        S0_ALL --> S0_K
        S0_K -. "llm-kiem-dinh.json" .-> S0_TU
    end

    subgraph P1["GIAI ĐOẠN 1A: 0:10–1:10 (Đúng xoay vai TEAM.md)"]
        CT["CT1 bien-dai-dien.csv -> CT2 tinh-tay.md -> CT3 thu-tu-choi.md<br/>(Dùng thời gian dư sau khi kiem_*.py hết ✗)"]
    end

    subgraph P2["GIAI ĐOẠN 1B: LAB 10 PHẦN A · 1:20–2:10 (3 máy độc lập)"]
        V1["1:20–1:34: Khánh chạy v1 -> push ket-qua/v1-*<br/>Tùng viết Mục 1 + rà Mục 2<br/>Tuấn điền Model Card Mục 4 & khung Mục 7"]
        V2["1:34–1:50: Khánh thử thu*, chốt dac-trung-v2, chạy v2, xóa thu*, push v2-*<br/>Tùng soạn khung Mục 5 + lý do bỏ biến<br/>Tuấn chốt Model Card Mục 1–3,5–6,8–9"]
        FAN_T["1:50–2:06 Tùng:<br/>Chọn hồ sơ bị từ chối<br/>Viết Mục 3, 4, 5 kiem-dinh.md"]
        FAN_TU["1:50–2:06 Tuấn:<br/>Model Card Mục 7 từ v2-cong-bang.md<br/>Model Card Mục 10 cho ứng viên"]
        FAN_K["1:50–2:10 Khánh:<br/>Chạy giai_thich.py cho Tùng<br/>Viết lab-10.md + chạy labkit"]
        V1 --> V2
        V2 --> FAN_T
        V2 --> FAN_TU
        V2 --> FAN_K
    end

    subgraph P3["GIAI ĐOẠN 1C: CHECKPOINT 2 · 2:10–3:00 (3 luồng song song)"]
        CP_T["Tùng: Chốt checkpoint-2.md<br/>Soát chéo A10 cả 5 file + Điểm yếu nhất"]
        CP_TU["Tuấn: Chốt Charter Ngày 10<br/>Chuẩn bị dàn ý trình bày 5 phút"]
        CP_K["Khánh: Chạy 4 script Phần B -> push 7 JSON<br/>Chạy labkit --checkpoint-2"]
        EXIT["2:45–3:00: Phiếu ra lớp (cá nhân, trên giấy)"]
        CP_T --> EXIT
        CP_TU --> EXIT
        CP_K --> EXIT
    end

    subgraph P4["GIAI ĐOẠN 2: SAU BUỔI -> 23:59 (Phần B & Nộp bài)"]
        PB_T["Tùng: Viết Mục 3 Khiếu nại<br/>(gửi Khánh qua chat)"]
        PB_TU["Tuấn: Viết Mục 4 Thiếu nhân khẩu<br/>(gửi Khánh qua chat)"]
        PB_K["Khánh: Viết Mục 1 Giao thoa & Mục 2 Rashomon<br/>Ghép toàn bộ tra-loi.md + Soát tay 7 JSON + Push"]
        LMS["Cả 3 cá nhân: Nộp link fork + làm Handout 25 trên LMS"]
        PB_T --> PB_K
        PB_TU --> PB_K
        PB_K --> LMS
    end

    P0 --> P1 --> P2 --> P3 --> P4
```

---

## 3. Ma trận sở hữu file (1 File = 1 Chủ · Triệt tiêu Merge Conflict)

| File / Thư mục | Chủ sở hữu duy nhất (được phép commit) | Người hỗ trợ / Review | Ghi chú quan trọng |
|---|---|---|---|
| `ngay-10/bien-dai-dien.csv` | Tùng *(Người gõ CT1)* | Tuấn (đọc), Khánh (chạy `kiem_bien_dai_dien.py`) | Chốt tại 0:30 |
| `ngay-10/tinh-tay.md` | Tuấn *(Người gõ CT2)* | Khánh (đọc), Tùng (chạy `kiem_tinh_tay.py`) | Chốt tại 0:50 |
| `ngay-10/thu-tu-choi.md` | Khánh *(Người gõ CT3)* | Tùng (đọc), Tuấn (chạy `kiem_thu_tu_choi.py`) | Chốt tại 1:10 |
| `ngay-10/kiem-dinh.md` | **Tùng** | Tuấn soát số khớp `ket-qua/` | Mục 2 commit **trước `v1`** |
| `ngay-10/dac-trung-v2.txt` | **Khánh** | Tùng & Tuấn thống nhất biến bỏ | Luôn khớp 100% với `ket-qua/v2-*` |
| `ket-qua/*` | **Khánh** | Không ai khác được commit | Đủ `v1-*`, `v2-*`, **7 JSON Phần B**; **xóa sạch `thu*`** |
| `ngay-10/lab-10.md` | **Khánh** | Tùng soát số liệu & nguồn | Đúng quy định Người chạy ghi trong `TEAM.md` |
| `ngay-10/lab-10-phan-b/tra-loi.md` | **Khóa 2 đợt:** Đợt 1 = **Tuấn** (Mục 0, 5, 6); Đợt 2 = **Khánh** (ghép Mục 1, 2, 3, 4) | Tùng & Tuấn gửi Mục 3, 4 qua chat hoặc file **ngoài repo** | Giữ nguyên nhãn trước dấu `:`, mọi số 2 chữ số thập phân |
| `capstone/khung-ai/model-card.md` | **Tuấn** | Tùng soát Mục 4, 7 & Chủ hệ thống | Đủ 10 mục (Mục 1–7 xong trước 2:06, Mục 8–10 xong trước 2:30) |
| `capstone/khung-ai/so-dang-ky-ai.csv`, `chinh-sach-ai.md`, `danh-gia-tac-dong.md`, DPIA (Ngày 6) | **Tùng** *(duy nhất phụ trách trọn bộ kết quả các buổi lab trước)* | Khánh kiểm bằng `labkit --checkpoint-2` | Không sửa `danh-muc-ai.csv` và `xep-loai-rui-ro.csv` (bản tham khảo sẵn có của lớp) |
| `capstone/van-hanh/charter-v0.md` | **Khóa 2 đợt:** Trước buổi = **Tùng** (chép Ngày 2–9); Trong lớp = **Tuấn** (điền mục Ngày 10) | Khánh kiểm bằng `labkit --checkpoint-2` | Không để sót `…`, `<...>`, `Điền ở Ngày 2–10` |
| `capstone/checkpoint-2.md` | **Tùng** | Khánh & Tuấn soát chéo 5 file A10 | Cột Khớp = `CO` ở cả 3 dòng |
| `TEAM.md` | **Khánh** *(dựng khung 1 commit từ đầu)* | Tùng & Tuấn điền mục `INDIVIDUAL` của mình sau cùng | Điền đủ nhóm đọc chéo & cột Phân công |

---

## 4. Lịch trình thực thi song song chi tiết

### Giai đoạn 0 · Trước buổi học (Song song 3 luồng độc lập · ~60 phút)

1. **Họp nhanh cả nhóm (15 phút):**
   - Cả 3 clone fork `K5-L3-Track5-DAY10-TTK-FairnessAudit` (nhánh `main`) và chạy `python3 check_setup.py` → xác nhận `Sẵn sàng` (Tùng chuẩn bị sẵn máy làm dự phòng cho Khánh).
   - Cả nhóm thống nhất 2 quyết định tiên nghiệm **trước khi chạy bất kỳ mô hình/script nào**:
     1. **Phần B Mục 0 · Thẻ vai** (chọn thước đo trong `DI, EO, EOdds, PP` + lý do cho 4 vai).
     2. **Phần A Mục 2 (`kiem-dinh.md`)** (chọn chỉ số công bằng chính + ngưỡng chấp nhận, ví dụ `DI >= 0.80`, gắn với quyết định tuyển dụng và nhãn lịch sử của DriverFast).
   - Cả 3 đọc qua `du-lieu/tom-tat-cong-bang-giai-thich.md` và tư liệu 3 chu trình (*chỉ đọc, chưa sửa file chu trình*).

2. **Chạy song song 3 luồng (45 phút):**

| Nguyễn Văn Tùng | Phạm Quang Tuấn | Nguyễn Nam Khánh |
|---|---|---|
| - Commit **Mục 2** của `ngay-10/kiem-dinh.md` *(chỉ số & ngưỡng trước `v1`)*<br>- **Làm trọn gói toàn bộ kết quả các buổi lab trước (Ngày 2–9):**<br>&nbsp;&nbsp;• Chép từ fork Ngày 9: `so-dang-ky-ai.csv`, `chinh-sach-ai.md`, `danh-gia-tac-dong.md` và các mục Ngày 2–9 của `capstone/van-hanh/charter-v0.md`<br>&nbsp;&nbsp;• Lấy DPIA từ fork Ngày 6 (chép vào repo hoặc ghi rõ đường dẫn fork Ngày 6)<br>&nbsp;&nbsp;• Kiểm tra `owner` của A10 ở toàn bộ file cũ khớp `Trưởng phòng Tuyển dụng tài xế`<br>- Nháp `capstone/checkpoint-2.md` (điền sẵn đường dẫn bằng chứng Ngày 6–9 và 4/5 cột bảng soát chéo A10) | - Commit **Mục 0 (Thẻ vai)** vào `ngay-10/lab-10-phan-b/tra-loi.md` → **báo Khánh ngay**<br>- Đọc `bao-cao-nha-cung-cap.md`, hoàn thiện **Mục 5 (Fairness theatre · 8đ)**<br>- Sau khi Khánh push `llm-kiem-dinh.json`, hoàn thiện **Mục 6 (Kiểm định LLM · 8đ)** vào `tra-loi.md` và commit *(kết thúc Đợt 1 `tra-loi.md`)*<br>- Nháp `model-card.md` (Mục 1–3, 5–6, 8–9) + nháp khung Charter Ngày 10 (ngoài repo hoặc note) | - Commit 1 lần dựng khung `TEAM.md` (bảng thành viên, bảng xoay vai, 3 heading `INDIVIDUAL`)<br>- Kiểm tra chạy thử bộ script (`check_setup.py`, `scripts/kiem_so_dang_ky.py`, `scripts/kiem_danh_gia.py` sau khi Tùng push file Ngày 9)<br>- **Sau khi Tuấn commit Mục 0:** chạy `python3 scripts/kiem_dinh_llm.py`, push `ket-qua/llm-kiem-dinh.json` cho Tuấn |

- **Sync Point S0 (Trước khi vào lớp):** Cả 3 `git pull` bản mới nhất. Xác nhận: (1) commit Mục 0 có trước `llm-kiem-dinh.json`, (2) commit Mục 2 đã nằm trên `main`, (3) chuỗi Chủ hệ thống A10 khớp giữa `danh-muc-ai.csv`, `so-dang-ky-ai.csv`, `danh-gia-tac-dong.md`, `model-card.md`.

---

### Giai đoạn 1 · Trong lớp (3 giờ · Bám sát lịch `README.md` & `CHECKPOINTS.md`)

| Khung giờ | Nguyễn Văn Tùng | Phạm Quang Tuấn | Nguyễn Nam Khánh | Điểm tự kiểm / Sync |
|---|---|---|---|---|
| **0:00–0:10** | Mở đầu COMPAS & bình chọn cùng lớp | Mở đầu COMPAS & bình chọn cùng lớp | Mở đầu COMPAS & bình chọn cùng lớp | Ghi câu trả lời đầu giờ |
| **0:10–0:30**<br>*(CT1)* | **Người gõ:** điền `ngay-10/bien-dai-dien.csv` (F01–F10), commit & push | **Người đọc:** đọc `dac-trung-de-xuat.csv`, soát lý do `ten_dem`, `tuoi`, `hon_nhan` | **Người chạy:** chạy `python3 scripts/kiem_bien_dai_dien.py` kiểm tra | Hết `✗` *(dư giờ mới rà nháp ngoài CT1)* |
| **0:30–0:50**<br>*(CT2)* | **Người chạy:** chạy `python3 scripts/kiem_tinh_tay.py` kiểm tra | **Người gõ:** điền `ngay-10/tinh-tay.md` (bảng 2 nhóm + 2 kết luận), commit & push | **Người đọc:** đọc `hai-muoi-ung-vien.csv`, tính tay kiểm chéo | Hết `✗`; giải thích được nghịch lý công bằng |
| **0:50–1:10**<br>*(CT3)* | **Người đọc:** đọc `giai-thich-h01232.md`, soát không lọt số/thuộc tính nhạy cảm | **Người chạy:** chạy `python3 scripts/kiem_thu_tu_choi.py` kiểm tra | **Người gõ:** điền `ngay-10/thu-tu-choi.md` (nêu rõ lý do thật cho Ủy ban), commit & push | Hết `✗`; giữ đúng xoay vai `TEAM.md` |
| **1:10–1:20** | Nghỉ 10 phút | Nghỉ 10 phút | Nghỉ 10 phút | — |
| **1:20–1:34**<br>*(Lab A · B1–2)* | Pull `v1-*`, điền **Mục 1** `kiem-dinh.md` (chỉ ra khu vực thấp nhất), rà lại Mục 2 đã commit | Cập nhật `model-card.md` **Mục 4** (khớp Mục 2) & dựng sẵn bảng khung Mục 7 | Chạy `huan_luyen.py --ten v1` & `do_cong_bang.py --ten v1` → **push `ket-qua/v1-*`** | **Sync S1 (1:26):** Có `v1-*` trên `main`; Mục 2 đã chốt trước giảm thiểu |
| **1:34–1:50**<br>*(Lab A · B3)* | Thống nhất biến bỏ với Khánh (từ CT1); soạn sẵn khung **Mục 5** (≥3 điều kiện cụ thể cho Ủy ban) | Chốt hoàn chỉnh `model-card.md` Mục 1–3, 5–6, 8–9 | Thử nghiệm `--ten thu1`/`thu2` → chốt `dac-trung-v2.txt` (bỏ `khu_vuc`, `thiet_bi`, `tuoi`, `gioi_tinh`, `hon_nhan` + cân trọng số/ngưỡng nếu cần) → chạy `v2` & `do_cong_bang --ten v2 --so-sanh v1` → **xóa sạch `thu*`** → **push `dac-trung-v2.txt` + `ket-qua/v2-*`** | **Sync S2 (1:50):** Mọi người `git pull` bản `v2-*` cuối *(lưu ý ghi lại các thử nghiệm `thu*` cho Tùng đưa vào Mục 3 Đánh đổi)* |
| **1:50–2:06**<br>*(Lab A · B4–5)* | Chọn 1 mã hồ sơ có `duyet=0` trong `v2-du-doan.csv` báo Khánh; viết trọn **Mục 3** (khớp bảng v1/v2 + ghi đánh đổi & chỉ số xấu đi), **Mục 4** (từ output `giai_thich.py`), **Mục 5** rồi push | Điền **Mục 7** (bảng theo nhóm lấy từ `ket-qua/v2-cong-bang.md`, có `n`) và **Mục 10** (tóm tắt cho ứng viên) của `model-card.md`, chạy `kiem_model_card.py` rồi push | Chạy ngay `giai_thich.py --ten v2 --ho-so H.....` gửi output cho Tùng; bắt đầu nháp `ngay-10/lab-10.md` | **3 luồng chạy song song toàn phần trên 3 máy riêng!** |
| **2:06–2:10**<br>*(Lab A · B6)* | Hỗ trợ sửa lỗi nếu `kiem_kiem_dinh.py` báo sai số | Kiểm chéo số trong `kiem-dinh.md` với `v1/v2-cong-bang.md` | Hoàn thiện 3 câu + nguồn đã kiểm trong `ngay-10/lab-10.md`; chạy `python3 -m labkit` | **Sync S3 (2:10):** `python3 -m labkit` in **`Sẵn sàng nộp`** |
| **2:10–2:45**<br>*(Checkpoint 2)* | Hoàn thiện `capstone/checkpoint-2.md` (đủ 7 dòng bằng chứng, soát chéo A10 **cả 5 file**, viết thật mục *Điểm yếu nhất*), push | Điền mục **"Công bằng và minh bạch của mô hình"** trong `charter-v0.md` (dựa trên Mục 2 & Mục 5); soạn dàn ý **trình bày 5 phút** | **2:10–2:20:** Chạy 4 script Phần B (`giao_thoa.py` v1/v2, `rashomon.py --cau-hinh ngay-10/dac-trung-v2.txt`, `khieu_nai.py` v1/v2, `thieu_nhan_khau.py` v2) → **push đủ 7 JSON Phần B**<br>**2:25–2:40:** Pull bài Tùng & Tuấn, chạy `python3 -m labkit --checkpoint-2`, kiểm `git diff --stat du-lieu/ scripts/` | **Sync S4 (2:40):** `python3 -m labkit --checkpoint-2` in **`Sẵn sàng nộp Checkpoint 2`**; sẵn sàng trình bày 5 phút |
| **2:45–3:00** | **Phiếu ra lớp (cá nhân, trên giấy)** | **Phiếu ra lớp (cá nhân, trên giấy)** | **Phiếu ra lớp (cá nhân, trên giấy)** | Kết thúc buổi học |

---

### Giai đoạn 2 · Sau buổi học → 23:59 (Hoàn thiện Phần B & Nộp bài)

> Tại thời điểm 2:45, nhóm đã xong toàn bộ Phần A, Checkpoint 2, **7 file JSON Phần B** và **Mục 0, 5, 6** trong `tra-loi.md`. Sau buổi chỉ còn **4 mục ngắn** (Mục 1, 2, 3, 4) — chạy song song trong ~30–40 phút:

| Thành viên | Việc cần làm (Song song) | Đầu ra |
|---|---|---|
| **Nguyễn Văn Tùng** | Đọc `ket-qua/v1-khieu-nai.json` và `v2-khieu-nai.json` → viết **Mục 3 (Đường khiếu nại · 6đ)** (giữ nguyên nhãn trước dấu `:`, số 2 chữ số thập phân) → gửi Khánh qua chat | Nội dung Mục 3 chuẩn định dạng |
| **Phạm Quang Tuấn** | Đọc `ket-qua/v2-thieu-nhan-khau.json` → viết **Mục 4 (Thiếu nhân khẩu học · 4đ)** → gửi Khánh qua chat; soát lại Mục 5 & 6 một lần nữa | Nội dung Mục 4 chuẩn định dạng |
| **Nguyễn Nam Khánh** | Đọc `v1/v2-giao-thoa.json` và `rashomon.json` → viết **Mục 1 (Giao thoa · 6đ)** & **Mục 2 (Rashomon · 6đ)** → **tích hợp Đợt 2 duy nhất** vào `ngay-10/lab-10-phan-b/tra-loi.md` → đối chiếu thủ công 100% nhãn + số với 7 file JSON → chạy lại `python3 -m labkit` và `python3 -m labkit --checkpoint-2` → commit & push lên `main` | `tra-loi.md` hoàn chỉnh + repo sạch |
| **Cả 3 (Cá nhân)** | 1. Tự điền khối `### @ten-github` trong `TEAM.md` (hoặc gửi Khánh ghép cùng lượt cuối)<br>2. Nộp **link fork** trên LMS *(mỗi người tự nộp)*<br>3. Hoàn thành **Handout 25** (bài về nhà cá nhân trên LMS) | Hoàn tất 100% trước 23:59 |

---

## 5. Quy tắc Git chống Merge Conflict & Bảo vệ bằng chứng

1. **1 File = 1 Chủ:** Không ai sửa file của người khác. Góp ý qua chat để chủ file tự sửa.
2. **Chỉ Khánh chạm `ket-qua/` và `ngay-10/dac-trung-v2.txt`.** Nếu thay đổi `dac-trung-v2.txt` sau khi đã chạy Phần B, **bắt buộc chạy lại** toàn bộ `v2`, `giao_thoa --ten v2`, `rashomon`, `khieu_nai --ten v2`, `thieu_nhan_khau --ten v2`.
3. **Cấm `git add .`:** Luôn stage đúng tên file mình sở hữu (`git add ngay-10/kiem-dinh.md`).
4. **Khóa lượt 2 đợt cho `tra-loi.md` và `charter-v0.md`:** Người đợt 1 commit & báo bàn giao xong mới tới người đợt 2 chỉnh sửa. Nội dung gửi ghép đi qua chat hoặc file nháp **nằm ngoài thư mục repo** (không để lọt file rác).
5. **Dấu thời gian commit bắt buộc:** Commit **Mục 0 Phần B** phải có trước `llm-kiem-dinh.json`; commit **Mục 2 `kiem-dinh.md`** phải có trước `v1` (và trước `v2`).
6. **Xóa sạch file thử nghiệm `thu*` (cả trên đĩa lẫn trên Git):** Trước khi push cuối, Khánh chạy `git ls-files ket-qua/` và `ls ket-qua/` để đảm bảo **không có bất kỳ file `thu*` nào**, nhưng vẫn ghi minh bạch các cấu hình đã thử trong phần *Đánh đổi* của Mục 3 (`kiem-dinh.md`).
7. **Bảo vệ thư mục cấm sửa:** Chạy `git diff --stat du-lieu/ scripts/` — bắt buộc ra **trống hoàn toàn**.

---

## 6. Checklist Kiểm tra chéo (Peer Review) trước khi nộp

### Kiểm tra 3 chiều

- **Tuấn soát Tùng (`kiem-dinh.md`, `checkpoint-2.md`):**
  - Mọi con số trong `kiem-dinh.md` khớp chính xác `ket-qua/v1-cong-bang.md` và `v2-cong-bang.md` (không làm tròn tùy tiện, **có `n` cạnh tỷ lệ**, nhóm `≥50 tuổi (n=40)` kết luận dè dặt).
  - Mã viết hoa đúng chuẩn (`BO_BIEN`, `TRONG_SO`, `NGUONG_NHOM`, `DUYET_CO_DIEU_KIEN`, `TRA_LAI`…).
  - Có ghi rõ đánh đổi, **không giấu chỉ số xấu đi sau giảm thiểu**.
  - Hồ sơ Mục 4 thực sự bị `v2` từ chối (`duyet=0`); lý do viết cho người, không nhắc giới tính/tuổi/nơi ở, thay đổi đề xuất khả thi.
  - Mục 5 có ít nhất **3 điều kiện cụ thể** cho Ủy ban.
- **Tùng soát Tuấn (`model-card.md`, `charter-v0.md` Ngày 10, Phần B Mục 0/4/5/6):**
  - `model-card.md` đủ **10 mục**, có bản tóm tắt cho ứng viên; Mục 4 khớp Mục 2 `kiem-dinh.md`; Mục 7 khớp `ket-qua/v2-cong-bang.md`.
  - Chủ hệ thống ghi chính xác **`Trưởng phòng Tuyển dụng tài xế`** (tuyệt đối không phải IT / Data Engineering).
  - Mục 5 Phần B (Fairness theatre) soát kỹ từng đoạn để tránh bắt nhầm (bị trừ điểm!).
- **Khánh soát tổng thể & kiểm thủ công Phần B *(vì `labkit` KHÔNG chấm nội dung Phần B)*:**
  - Chạy `python3 -m labkit` → **`Sẵn sàng nộp`**.
  - Chạy `python3 -m labkit --checkpoint-2` → **`Sẵn sàng nộp Checkpoint 2`**.
  - **Soát tay bảng A10 ở đủ 5 file** (`danh-muc-ai.csv`, `xep-loai-rui-ro.csv`, `so-dang-ky-ai.csv`, `danh-gia-tac-dong.md`, `model-card.md`) — vì `kiem_checkpoint2.py` chỉ tự so 3 file và chỉ in cảnh báo.
  - **Soát đủ đúng 7 file JSON Phần B** trong `ket-qua/`:
    - `v1-giao-thoa.json`, `v2-giao-thoa.json`
    - `rashomon.json`
    - `v1-khieu-nai.json`, `v2-khieu-nai.json`
    - `v2-thieu-nhan-khau.json`
    - `llm-kiem-dinh.json`
  - **Soát tay `ngay-10/lab-10-phan-b/tra-loi.md`:** không còn `…`, giữ nguyên 100% nhãn trước dấu `:`, mọi số khớp file JSON và viết đủ 2 chữ số thập phân.
  - Xác nhận đã xóa sạch `ket-qua/thu*` và `git diff --stat du-lieu/ scripts/` rỗng.

---

## 7. Quản trị rủi ro & Phương án dự phòng

| Rủi ro | Dấu hiệu / Hệ quả | Cách phòng ngừa & xử lý ngay |
|---|---|---|
| `v2` không đạt ngưỡng đã đặt ở Mục 2 | Áp lực muốn sửa lại chỉ số cho "đẹp số" | **Không đổi chỉ số.** Ghi trung thực kết quả & đánh đổi, đề xuất `TRA_LAI` hoặc `DUYET_CO_DIEU_KIEN` với điều kiện cụ thể (vẫn đạt điểm tối đa theo `RUBRIC.md`). |
| Đổi `dac-trung-v2.txt` sau khi đã chạy Phần B | File `rashomon.json` và `v2-*.json` lệch với cấu hình cuối | Khánh chạy lại toàn bộ nhóm script phụ thuộc `v2` (~1 phút) rồi thông báo cho Tùng & Tuấn cập nhật số. |
| Trục trặc Git push/pull trong khung giờ gắt 1:20–2:10 | Tùng và Tuấn bị chặn không thấy bảng số `v1`/`v2` | Khánh chia sẻ màn hình hoặc gửi trực tiếp nội dung `v1-cong-bang.md` / `v2-cong-bang.md` qua chat để Tùng & Tuấn làm việc ngay, sync Git sau. |
| Máy Khánh gặp sự cố | Tắc toàn bộ pipeline chạy script | Tùng đã chạy `check_setup.py` từ trước buổi để làm **Runner dự phòng** ngay lập tức. |
| Tùng quá tải lúc 2:10–2:45 (`checkpoint-2.md`) | Không kịp soát 5 file A10 trước `labkit --checkpoint-2` | Nháp sẵn `checkpoint-2.md` và 4/5 cột A10 từ **Giai đoạn 0 (trước buổi)**; trong lớp chỉ điền phần còn lại của Model card và *Điểm yếu nhất*. |
