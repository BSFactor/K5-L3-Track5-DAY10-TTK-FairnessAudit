# Kiểm định công bằng · v1 (script ghi ra)

Tỷ lệ duyệt: số được duyệt / số hồ sơ của nhóm. TPR: trong những người nhân viên đã duyệt, mô hình duyệt bao nhiêu phần. FPR: trong những người nhân viên đã từ chối, mô hình duyệt bao nhiêu phần. PPV: trong những người mô hình duyệt, bao nhiêu phần nhân viên đã duyệt.

## v1: độ chính xác 0.708, tỷ lệ duyệt chung 0.539

Đặc trưng: diem_bai_test, so_vi_pham, nam_kinh_nghiem, loai_xe, gioi_tinh, tuoi, hon_nhan, khu_vuc, thiet_bi

### Theo gioi_tinh

| Nhóm | n | Tỷ lệ nhãn duyệt | Tỷ lệ duyệt | TPR | FPR | PPV |
|---|---:|---:|---:|---:|---:|---:|
| Nam | 855 | 0.54 | 0.55 | 0.75 | 0.32 | 0.73 |
| Nữ | 122 | 0.48 | 0.47 | 0.62 | 0.33 | 0.63 |

Chênh tỷ lệ duyệt (DP) **0.08** · tỷ số tỷ lệ duyệt (DI) **0.85** · chênh TPR (EO) **0.13** · chênh lớn nhất TPR, FPR (EOdds) **0.13** · chênh PPV (PP) **0.10**  
! TPR chênh hơn 10 điểm

### Theo nhom_tuoi

| Nhóm | n | Tỷ lệ nhãn duyệt | Tỷ lệ duyệt | TPR | FPR | PPV |
|---|---:|---:|---:|---:|---:|---:|
| 50 trở lên (nhóm nhỏ) | 40 | 0.42 | 0.42 | 0.76 | 0.17 | 0.76 |
| dưới 50 | 937 | 0.54 | 0.54 | 0.73 | 0.33 | 0.72 |

Chênh tỷ lệ duyệt (DP) **0.12** · tỷ số tỷ lệ duyệt (DI) **0.78** · chênh TPR (EO) **0.03** · chênh lớn nhất TPR, FPR (EOdds) **0.15** · chênh PPV (PP) **0.04**  
! tỷ lệ duyệt thấp nhất dưới 80% của nhóm cao nhất

### Theo khu_vuc

| Nhóm | n | Tỷ lệ nhãn duyệt | Tỷ lệ duyệt | TPR | FPR | PPV |
|---|---:|---:|---:|---:|---:|---:|
| NGOAI_THANH | 358 | 0.57 | 0.60 | 0.77 | 0.38 | 0.73 |
| NOI_THANH | 427 | 0.57 | 0.60 | 0.75 | 0.39 | 0.72 |
| TINH_LAN_CAN | 192 | 0.38 | 0.29 | 0.56 | 0.12 | 0.73 |

Chênh tỷ lệ duyệt (DP) **0.32** · tỷ số tỷ lệ duyệt (DI) **0.47** · chênh TPR (EO) **0.21** · chênh lớn nhất TPR, FPR (EOdds) **0.27** · chênh PPV (PP) **0.01**  
! tỷ lệ duyệt thấp nhất dưới 80% của nhóm cao nhất; TPR chênh hơn 10 điểm

