---
title: Sổ Đăng ký Chứng từ ghi sổ (S02b-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S02b-DN
report_id: l10n_vn_xb_account_reports_tt200:s02bdn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ Đăng ký Chứng từ ghi sổ (S02b-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Đăng ký Chứng từ ghi sổ (S02b-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Đăng ký Chứng từ ghi sổ (S02b-DN) dùng để liệt kê và theo dõi các bút toán phát sinh trong kỳ kế toán. Nhân viên kế toán sử dụng báo cáo này để kiểm tra chi tiết các dòng định khoản từ các chứng từ đã ghi sổ. Dữ liệu báo cáo được lấy từ các bút toán của chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Đăng ký Chứng từ ghi sổ (S02b-DN) | Hiển thị đầy đủ tính năng kế toán |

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
*   Dữ liệu được lấy từ các bút toán kế toán (Account Move Lines) thuộc công ty hiện tại.
*   Hệ thống lọc dữ liệu dựa trên các điều kiện chọn từ bộ lọc báo cáo, bao gồm khoảng ngày và các điều kiện khác từ cấu hình báo cáo.
*   Các dòng dữ liệu có số tiền Nợ và Số tiền Có đều bằng 0 sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được liên kết với các thông tin từ Chứng từ kế toán (Account Moves), Hệ thống tài khoản (Accounts), Nhật ký (Journals) và Đối tác (Partners).
*   Kết quả được sắp xếp theo Ngày, Mã chứng từ và ID của bút toán.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và tiêu đề của sổ đăng ký chứng từ. Nội dung báo cáo được trình bày theo các dòng dữ liệu chi tiết của từng bút toán.

Báo cáo được sắp xếp theo thứ tự:
1. Ngày chứng từ.
2. Mã số chứng từ.
3. Số thứ tự dòng.

Các dòng dữ liệu được nhóm theo mã số chứng từ. Hệ thống loại bỏ các dòng có cả số dư Nợ và Số dư Có đều bằng 0.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số hiệu | Số hiệu | `voucher_number` | [?] | [?] | [?] | [?] |
| Ngày tháng | Ngày tháng | `date` | [?] | [?] | [?] | [?] |
| Diễn giải | Diễn giải | `description` | [?] | [?] | [?] | [?] |
| Tiền | Tiền | `amount` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Số hiệu | Ngày tháng | Diễn giải | Tiền |
|---|---|---|---|
| ĐK001 | 01/01/2024 | Thu tiền khách hàng | 1.000.000 |
| ĐK002 | 02/01/2024 | Chi phí văn phòng | 500.000 |
| ĐK003 | 03/01/2024 | Thuế GTGT đầu vào | 200.000 |

Kiểm tra phép tính:
1.000.000 + 500.000 + 200.000 = 1.700.000 (Tổng cộng)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Đăng ký Chứng từ ghi sổ (S02b-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo thiếu dòng dữ liệu khi chọn bộ lọc Khoảng ngày?
Hệ thống lọc dữ liệu dựa trên Khoảng ngày và Sổ nhật ký. Nếu dữ liệu nằm ngoài khoảng ngày chọn, dòng dữ liệu sẽ bị ẩn.

#### Vì sao số liệu báo cáo không khớp với kỳ trước?
Bộ lọc So sánh kỳ không được bật mặc định nên báo cáo không hiển thị dữ liệu so sánh.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
