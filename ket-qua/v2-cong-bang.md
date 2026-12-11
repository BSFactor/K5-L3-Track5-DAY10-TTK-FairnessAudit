# Kiểm định công bằng · v2 (script ghi ra)

Tỷ lệ duyệt: số được duyệt / số hồ sơ của nhóm. TPR: trong những người nhân viên đã duyệt, mô hình duyệt bao nhiêu phần. FPR: trong những người nhân viên đã từ chối, mô hình duyệt bao nhiêu phần. PPV: trong những người mô hình duyệt, bao nhiêu phần nhân viên đã duyệt.

## v2: độ chính xác 0.692, tỷ lệ duyệt chung 0.550

Đặc trưng: diem_bai_test, so_vi_pham, nam_kinh_nghiem, loai_xe

### Theo gioi_tinh

| Nhóm | n | Tỷ lệ nhãn duyệt | Tỷ lệ duyệt | TPR | FPR | PPV |
|---|---:|---:|---:|---:|---:|---:|
| Nam | 855 | 0.54 | 0.56 | 0.74 | 0.34 | 0.72 |
| Nữ | 122 | 0.48 | 0.51 | 0.62 | 0.41 | 0.58 |

Chênh tỷ lệ duyệt (DP) **0.05** · tỷ số tỷ lệ duyệt (DI) **0.91** · chênh TPR (EO) **0.12** · chênh lớn nhất TPR, FPR (EOdds) **0.12** · chênh PPV (PP) **0.14**  
! TPR chênh hơn 10 điểm

### Theo nhom_tuoi

| Nhóm | n | Tỷ lệ nhãn duyệt | Tỷ lệ duyệt | TPR | FPR | PPV |
|---|---:|---:|---:|---:|---:|---:|
| 50 trở lên (nhóm nhỏ) | 40 | 0.42 | 0.53 | 0.88 | 0.26 | 0.71 |
| dưới 50 | 937 | 0.54 | 0.55 | 0.72 | 0.35 | 0.70 |

Chênh tỷ lệ duyệt (DP) **0.03** · tỷ số tỷ lệ duyệt (DI) **0.95** · chênh TPR (EO) **0.16** · chênh lớn nhất TPR, FPR (EOdds) **0.16** · chênh PPV (PP) **0.01**  
! TPR chênh hơn 10 điểm

### Theo khu_vuc

| Nhóm | n | Tỷ lệ nhãn duyệt | Tỷ lệ duyệt | TPR | FPR | PPV |
|---|---:|---:|---:|---:|---:|---:|
| NGOAI_THANH | 358 | 0.57 | 0.55 | 0.71 | 0.34 | 0.73 |
| NOI_THANH | 427 | 0.57 | 0.55 | 0.72 | 0.32 | 0.75 |
| TINH_LAN_CAN | 192 | 0.38 | 0.55 | 0.79 | 0.40 | 0.54 |

Chênh tỷ lệ duyệt (DP) **0.01** · tỷ số tỷ lệ duyệt (DI) **0.99** · chênh TPR (EO) **0.08** · chênh lớn nhất TPR, FPR (EOdds) **0.08** · chênh PPV (PP) **0.21**

## So với v1

| Nhóm | Chỉ số | v1 | v2 |
|---|---|---:|---:|
| tất cả | độ chính xác | 0.708 | 0.692 |
| gioi_tinh | DI | 0.85 | 0.91 |
| gioi_tinh | EO | 0.13 | 0.12 |
| nhom_tuoi | DI | 0.78 | 0.95 |
| nhom_tuoi | EO | 0.03 | 0.16 |
| khu_vuc | DI | 0.47 | 0.99 |
| khu_vuc | EO | 0.21 | 0.08 |
