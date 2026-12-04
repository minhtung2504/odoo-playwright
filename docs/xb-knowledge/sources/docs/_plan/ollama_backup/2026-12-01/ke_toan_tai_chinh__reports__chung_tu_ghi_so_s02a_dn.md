---
title: Chứng từ ghi sổ (S02a-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S02a-DN
report_id: l10n_vn_xb_account_reports_tt200:s02adn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Chứng từ ghi sổ (S02a-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Chứng từ ghi sổ (S02a-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Chứng từ ghi sổ (S02a-DN) được sử dụng để theo dõi chi tiết các nghiệp vụ phát sinh trên từng tài khoản kế toán trong một khoảng thời gian nhất định. Nhân viên kế toán sử dụng báo cáo này để kiểm tra sự biến động của số dư và các dòng phát sinh từ các bút toán. Dữ liệu của báo cáo được trích xuất từ các bút toán và dòng định khoản của các chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Chứng từ ghi sổ (S02a-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán và chi tiết bút toán trong hệ thống.
*   Hệ thống lọc dữ liệu theo công ty hiện tại của người dùng.
*   Dữ liệu được lọc theo khoảng ngày và các điều kiện khác từ bộ lọc báo cáo.
*   Chỉ lấy các dòng có số tiền Nợ hoặc số tiền Có khác 0.
*   Dữ liệu được lấy từ các trường: ngày ghi sổ, số tiền Nợ, số tiền Có, diễn giải, tài khoản kế toán, bút toán, mã sổ nhật ký, mã tài khoản, tên tài khoản và tên đối tác.
*   Dữ liệu được sắp xếp theo ngày ghi sổ, mã bút toán và ID của dòng chi tiết.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và bộ lọc dữ liệu. Nội dung báo cáo được tổ chức theo các dòng phát sinh từ các bút toán, hiển thị chi tiết các tài khoản kế toán và thông tin đối tác liên quan.

Báo cáo được sắp xếp theo thứ tự:
1. Ngày hạch toán
2. Mã chứng từ
3. ID dòng hạch toán

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Trích yếu | Trích yếu | `description` | [?] | Lấy từ trường mô tả của bút toán. Nếu không có, lấy từ tên của chứng từ. | Mô tả của bút toán (account_move_line.name) | [Code] |
| Số hiệu tài khoản - Nợ | Số hiệu tài khoản - Nợ | `debit_account` | [?] | Lấy từ trường tài khoản của bút toán. | Số hiệu tài khoản Nợ (account_move_line.account_id) | [Code] |
| Số hiệu tài khoản - Có | Số hiệu tài khoản - Có | `credit_account` | [?] | Lấy từ trường tài khoản của bình phương bút toán. | Số hiệu tài khoản Có (account_move_line.account_id) | [Code] |
| Số tiền | Số tiền | `amount` | [?] | Lấy từ trường số tiền Nợ hoặc Có của bút toán. | Số tiền (account_move_line.debit hoặc account_move_line.credit) | [Code] |
| Ghi chú | Ghi chú | `notes` | [?] | Lấy từ trường ghi chú của bút toán. | Ghi chú (account_move_line.notes) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Trích yếu | Số hiệu tài khoản - Nợ | Số hiệu tài khoản - Có | Số tiền | Ghi chú |
|---|---|---|---|---|
| Thanh toán lương | 112 | - | 10,000,000 | Đã thanh toán |
| Thuế GTGT đầu vào | 133 | 111 | 500,000 | Thuế tháng 10 |
| Chi phí quản lý | 642 | 112 | 2,000,000 | Chi phí điện |

Phép tính kiểm tra:
10,000,000 (Số tiền) = 10,000,000 (Số tiền)
500,000 (Số tiền) = 500,000 (Số tiền)
2,000,000 (Số tiền) = 2,000,000 (Số tiền)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Chứng từ ghi sổ (S02a-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số tiền lấy từ đâu?
Lấy từ trường số tiền Nợ hoặc Có của bút toán. Nguồn: Số tiền. Xem mục 7.

#### Cột Trích yếu lấy từ đâu?
Lấy từ trường mô tả của bút toán. Nếu không có, lấy từ tên của chứng từ. Nguồn: Mô tả của bút toán. Xem mục 7.

#### Cột Số hiệu tài khoản - Nợ lấy từ đâu?
Lấy từ trường tài khoản của bút toán. Nguồn: Số hiệu tài khoản Nợ. Xem mục 7.

#### Cột Số hiệu tài khoản - Có lấy từ đâu?
Lấy từ trường tài khoản của bình phương bút toán. Nguồn: Số hiệu tài khoản Có. Xem mục 7.

#### Cột Ghi chú lấy từ đâu?
Lấy từ trường ghi chú của bút toán. Nguồn: Ghi chú. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng so sánh kỳ?
Bộ lọc So sánh kỳ không được bật.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
