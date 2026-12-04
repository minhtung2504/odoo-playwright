---
title: Tổng hợp số phát sinh theo tài khoản đối ứng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:account_counterpart_summary_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Tổng hợp số phát sinh theo tài khoản đối ứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Tổng hợp số phát sinh theo tài khoản đối ứng được sử dụng để tổng hợp và theo dõi số dư phát sinh của các tài khoản kế toán dựa trên tài khoản đối ứng. Bộ phận kế toán sử dụng báo cáo này để kiểm tra sự biến động của các tài khoản và đối chiếu dữ liệu giữa các kỳ. Dữ liệu của báo cáo được lấy từ các bút toán phát sinh trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Phân cấp tài khoản | không |
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Đối tác | không |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |
| Sổ nhật ký | không |
| Tài khoản | có |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng định khoản (`move.line.views`).
*   Hệ thống lọc các dòng định khoản dựa trên các điều kiện từ tùy chọn báo cáo (khoảng ngày, công ty, v.v.) và thuộc về các tài khoản được chọn.
*   Danh sách tài khoản bao gồm các tài khoản được chọn trực tiếp và các tài khoản con của chúng (có mã bắt đầu bằng mã của tài khoản cha).
*   Dữ liệu được nhóm theo tài khoản đối ứng (`ctp_account_id`).
*   Các dòng định khoản không có tài khoản đối ứng sẽ bị loại khỏi danh sách nhóm.
*   Các dòng định khoản có cùng tài khoản đối ứng sẽ được cộng dồn giá trị Nợ và Có.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng dòng tiêu đề hiển thị danh sách các tài khoản được chọn kèm theo kỳ báo cáo.

Báo cáo được nhóm và hiển thị theo Tài khoản đối ứng. Các dòng dữ liệu được nhóm theo mã và tên của tài khoản đối ứng.

Dữ liệu được sắp xếp theo Tài khoản đối ứng.

Dòng tổng nằm ở cuối mỗi nhóm tài khoản đối ứng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| TK ĐỐI ỨNG | COUNTERPART ACCOUNT | `cp_code` | Mã tài khoản đối ứng. | Lấy từ trường ctp_account_code của dòng bút toán. | Mã tài khoản đối ứng (ctp_account_code) | [Code] |
| TÊN TK ĐỐI ỨNG | COUNTERPART ACCOUNT NAME | `cp_name` | Tên tài khoản đối ứng. | Lấy từ trường ctp_account_name của dòng bút toán. | Tên tài khoản đối ứng (ctp_account_name) | [Code] |
| TÀI KHOẢN | ACCOUNT | `acct_code` | Mã tài khoản. | Lấy từ trường code của tài khoản. | Mã tài khoản (account.account.code) | [Code] |
| TK Đ.ỨNG | COUNTERPART ACC | `acct_cp_code` | Mã tài khoản đối ứng. | Lấy từ trường ctp_account_code của dòng bút toán. | Mã tài khoản đối ứng (ctp_account_code) | [Code] |
| PS NỢ | DEBIT | `debit` | Số phát sinh bên Nợ. | Tổng hợp từ trường debit của các dòng bút toán cùng tài khoản đối ứng. | Số phát sinh bên Nợ (debit) | [Code] |
| PS CÓ | CREDIT | `credit` | Số phát sinh Có của bút toán. | Lấy giá trị từ trường credit của bút toán. | Số phát sinh Có của bút toán (credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| TK ĐỐI ỨNG | TÊN TK ĐỐI ỨNG | TÀI KHOẢN | PS NỢ | PS CÓ |
|---|---|---|---|---|
| 111 | Tiền mặt | 111 | 100.000.000 | - |
| 131 | Phải thu khách hàng | 131 | - | 50.000.000 |
| 331 | Phải trả người bán | 331 | 20.000.000 | - |
| **Tổng cộng** | | | **120.000.000** | **50.000.000** |

Kiểm tra phép tính:
100.000.000 (PS NỢ) + 0 (PS CÓ) = 100.000.000 (Tổng PS NỢ của tài khoản 111)
0 (PS NỢ) + 50.000.000 (PS CÓ) = 50.000.000 (Tổng PS CÓ của tài khoản 131)
20.000.000 (PS NỢ) + 0 (PS CÓ) = 20.000.000 (Tổng PS NỢ của tài khoản 331)
100.000.000 + 20.000.000 = 120.000.000 (Tổng PS NỢ)
0 + 50.000.000 = 50.000.000 (Tổng PS CÓ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột PS NỢ lấy từ đâu?
Tổng hợp từ trường debit của các dòng bút toán cùng tài khoản đối ứng. Nguồn: Số phát sinh bên Nợ (debit). Xem mục 7.

#### Cột PS CÓ lấy từ đâu?
Lấy giá trị từ trường credit của bút toán. Nguồn: Số phát sinh Có của bút toán (credit). Xem mục 7.

#### Cột TK ĐỐI ỨNG lấy từ đâu?
Lấy từ trường ctp_account_code của dòng bút toán. Nguồn: Mã tài khoản đối ứng. Xem mục 7.

#### Cột TÊN TK ĐỐI ỨNG lấy từ đâu?
Lấy từ trường ctp_account_name của dòng bút toán. Nguồn: Tên tài khoản đối ứng. Xem mục 7.

#### Cột TÀI KHOẢN lấy từ đâu?
Lấy từ trường code của tài khoản. Nguồn: Mã tài khoản. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-252)?
Hệ thống sử dụng quyền sudo để lấy cấu hình kế toán từ hệ thống, có thể gây rủi ro bảo mật nếu người dùng không có quyền truy cập vào cấu hình này. Người dùng có thể xem được dữ liệu cấu hình hệ thống mà không được phép. Xem mục 13.

#### Vì sao báo cáo thiếu dòng của các tài khoản?
Do bộ lọc Tài khoản đang được bật và hệ thống chỉ hiển thị các tài khoản có trong bộ lọc này.

#### Vì sao báo cáo không hiển thị dòng tổng?
Hệ thống không có dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo thiếu các bút toán chưa vào sổ?
{

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-252 | Hệ thống sử dụng quyền sudo để lấy cấu hình kế toán từ hệ thống, có thể gây rủi ro bảo mật nếu người dùng không có quyền truy cập vào cấu hình này. | Người dùng có thể xem được dữ liệu cấu hình hệ thống mà không được phép. | Trung bình | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
