---
title: Chứng từ ghi sổ (S02a-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S02a-DN
report_id: l10n_vn_xb_account_reports_tt200:s02adn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Chứng từ ghi sổ (S02a-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Chứng từ ghi sổ (S02a-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Chứng từ ghi sổ (S02a-DN) được sử dụng để theo dõi và đối chiếu các nghiệp vụ phát sinh trên các tài khoản kế toán trong một khoảng thời gian nhất định. Báo cáo này phục vụ cho kế toán viên và người quản lý tài chính nhằm kiểm tra chi tiết các dòng định khoản, đảm bảo tính chính xác của việc ghi sổ. Dữ liệu báo cáo được lấy từ các bút toán và dòng định khoản của các chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Chứng từ ghi sổ (S02a-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các bút toán kế toán trong khoảng thời gian được chọn và thuộc công ty hiện tại.
*   Lấy dữ liệu từ các bút toán có số tiền Nợ hoặc số tiền Có khác 0.
*   Lấy thông tin chi tiết bao gồm ngày định khoản, số tiền Nợ, số tiền Có, diễn giải, tài khoản kế toán, mã sổ nhật ký, mã tài khoản, tên tài khoản và tên đối tác.
*   Loại bỏ các dòng có cả số tiền Nợ và số tiền Có đều bằng 0.
*   Dữ liệu được sắp xếp theo ngày định khoản, mã bút toán và ID của dòng bút toán.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và bộ lọc dữ liệu. Nội dung báo cáo được chia thành các nhóm dòng dựa trên mã số bút toán (Move ID).

Thứ tự sắp xếp của báo cáo được quy định theo các tiêu chí sau:
1. Ngày hạch toán.
2. Mã số bút toán.
3. ID của dòng hạch toán.

Dòng tổng được hiển thị dựa trên mã số bút toán. Hệ thống nhóm các dòng có cùng mã số bút toán và hiển thị tổng cộng cho mỗi nhóm này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Trích yếu | Trích yếu | `description` | Nội dung của bút toán. | Lấy từ trường description của dòng bút toán. Nếu không có, lấy từ tên của bút toán. | Trích yếu của dòng bút toán (account_move_line.description) | [Code] |
| Số hiệu tài khoản - Nợ | Số hiệu tài khoản - Nợ | `debit_account` | Số hiệu tài khoản ghi nợ. | Lấy từ trường account_id của dòng bút toán. | Số hiệu tài khoản - Nợ (account_move_line.account_id) | [Code] |
| Số hiệu tài khoản - Có | Số hiệu tài khoản - Có | `credit_account` | [?] | Lấy từ vào trường account_id của dòng bút toán. | Số hiệu tài khoản - Có (account_move_line.account_id) | [Code] |
| Số tiền | Số tiền | `amount` | Số tiền của dòng bút toán. | Lấy từ trường debit hoặc credit của dòng bút toán. | Số tiền (account_move_line.debit/credit) | [Code] |
| Ghi chú | Ghi chú | `notes` | Cột cho biết nội dung ghi chú của bút toán. | Lấy từ trường description của bút toán. | Ghi chú của bút toán (account_move_line.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Chứng từ ghi sổ (S02a-DN) hiển thị chi tiết các dòng bút toán trong hệ thống kế toán. Người dùng có thể xem báo cáo này tại đường dẫn: Kế toán → Báo cáo → Báo cáo tổng hợp → Chứng từ ghi sổ (S02a-DN).

#### Cấu trúc báo cáo
Báo cáo bao gồm các cột thông tin sau:



#### Ví dụ số liệu minh họa
Ví dụ về cách hiển thị dữ liệu trên báo cáo với các số liệu minh họa:

| Trích yếu | Số hiệu tài khoản - Nợ | Số hiệu tài khoản - Có | Số tiền | Ghi chú |
|---|---|---|---|---|
| Thu tiền mặt | 1111 | - | 1000 | Thu tiền mặt |
| Chi tiền mặt | - | 1111 | 1000 | Chi tiền mặt |
| Thuế GTGT | 1331 | - | 500 | Thuế GTGT |

Kiểm tra phép tính:
1000 + 500 = 1500

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Chứng từ ghi sổ (S02a-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số tiền lấy từ đâu?
Lấy từ trường debit hoặc credit của dòng bút toán. Nguồn: Số tiền. Xem mục 7.

#### Cột Trích yếu lấy từ đâu?
Lấy từ trường description của dòng bút toán. Nếu không có, lấy từ tên của bút toán. Nguồn: Trích yếu của dòng bút toán. Xem mục 7.

#### Cột Số hiệu tài khoản - Nợ lấy từ đâu?
Lấy từ trường account_id của dòng bút toán. Nguồn: Số hiệu tài khoản - Nợ. Xem mục 7.

#### Cột Số hiệu tài khoản - Có lấy từ đâu?
Lấy từ vào trường account_id của dòng bút toán. Nguồn: Số hiệu tài khoản - Có. Xem mục 7.

#### Cột Ghi chú lấy từ đâu?
Lấy từ trường description của bút toán. Nguồn: Ghi chú của bút toán. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng so sánh kỳ?
Bộ lọc So sánh kỳ không được bật.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
