---
title: Sổ chi tiết thuế GTGT được miễn giảm (S63-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S63-DN
report_id: l10n_vn_xb_account_reports_tt200:s63dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ chi tiết thuế GTGT được miễn giảm (S63-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo thuế → Sổ chi tiết thuế GTGT được miễn giảm (S63-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết thuế GTGT được miễn giảm (S63-DN) dùng để theo dõi và quản lý các khoản thuế giá trị gia tăng được miễn giảm theo quy định của pháp luật. Kế toán sử dụng báo cáo này để tổng hợp số liệu từ các bút toán phát sinh trên các tài khoản thuộc nhóm 133. Báo cáo được lập dựa trên dữ liệu từ các dòng bút toán của các tài khoản kế toán có mã bắt đầu bằng 133 và có trạng thái đã ghi sổ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Sổ chi tiết thuế GTGT được miễn giảm (S63-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các bút toán có tài khoản thuộc loại 133 (Thuế GTGT được khấu trừ).
*   Chỉ lấy các bút toán có trạng thái Đã ghi sổ.
*   Lọc theo công ty và nhật ký nếu người dùng chọn trong bộ lọc.
*   Dữ liệu được lọc trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
*   Các bút toán không thuộc tài khoản 133 hoặc chưa được ghi sổ sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng thông tin chung về đơn vị và kỳ báo cáo. Nội dung báo cáo được nhóm theo từng tài khoản thuộc loại 133.

Dữ liệu được sắp xếp theo thứ tự:
1. Tài khoản: Sắp xếp theo mã tài khoản.
2. Ngày: Sắp xếp theo ngày phát sinh.
3. Số bút toán: Sắp xếp theo số bút toán.
4. ID: Sắp xếp theo ID của dòng bút toán.

Dòng tổng được hiển thị sau mỗi nhóm tài khoản.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Ngày | `posting_date` | Ngày của bút toán. | Lấy từ trường Ngày (posting_date). | Ngày của bút toán (posting_date) | [Code] |
| Số | Số | `voucher_number` | Số của chứng từ. | Lấy từ trường Số (voucher_number). | Số của chứng từ (voucher_number) | [Code] |
| Khách hàng | Khách hàng | `partner_name` | Tên khách hàng. | Lấy từ trường Khách hàng (partner_name). | Tên khách hàng (partner_name) | [Code] |
| Diễn giải | Diễn giải | `description` | Diễn giải của bút toán. | Lấy từ trường Diễn giải (description). | Diễn giải của bút toán (description) | [Code] |
| TK đối ứng | TK đối ứng | `counterpart_account` | Số tài khoản đối ứng. | Lấy từ trường TK đối ứng (counterpart_account). | Số tài khoản đối ứng (counterpart_account) | [?] |
| Số dư đầu kỳ - Nợ | Số dư đầu kỳ - Nợ | `opening_debit` | [?] | [?] | [?] | [?] |
| Số dư đầu kỳ - Có | Số dư đầu kỳ - Có | `opening_credit` | [?] | [?] | [?] | [?] |
| Số phát sinh - Nợ | Số phát sinh - Nợ | `debit` | [?] | [?] | [?] | [?] |
| Số phát sinh - Có | Số phát sinh - Có | `credit` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Hệ thống tính toán số dư đầu kỳ cho từng tài khoản dựa trên các bút toán có ngày trước ngày bắt đầu (`date_from`).
- Công thức:
  - Số dư Nợ = Tổng các bút toán có ngày < `date_from` và thuộc tài khoản tương ứng.
  - Số dư Có = Tổng các bút toán có ngày < `date_from` và thuộc tài khoản tương ứng.
- Quy tắc ngày: Tính toán dựa trên điều kiện ngày nhỏ hơn ngày bắt đầu (`<`).
- Quy tắc làm tròn: Chưa xác định [?].

Dòng phát sinh
Hệ thống lấy các bút toán trong khoảng thời gian từ `date_from` đến `date_to`.
- Công thức:
  - Số phát sinh Nợ = Tổng các bút toán trong khoảng thời gian `[date_from, date_to]`.
  - Số phát sinh Có = Tổng các bút toán trong khoảng thời gian `[date_from, date_to]`.
- Quy tắc ngày: Tính toán dựa trên điều kiện ngày lớn hơn hoặc bằng `date_from` và nhỏ hơn hoặc bằng `date_to`.
- Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Hệ thống chưa có logic tính toán số dư cuối kỳ trong đoạn mã hiện tại.

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Số liệu minh họa. Điều kiện: Thuế GTGT được miễn giảm theo quy định của Nhà nước. Tài khoản 1331.

| Ngày | Số hiệu | Diễn giải | TK đối ứng | PS Nợ | PS Có | Số dư Nợ | Số dư Có |
|---|---|---|---|---|---|---|---|
| - | - | Số dư đầu kỳ | - | - | - | - | - |
| 01/01 | CT-001 | Thuế GTGT được miễn giảm cho mặt hàng A | 1331 | 100.000.000 | - | 100.000.000 | - |
| 05/01 | CT-02 | - | 1331 | 50.000.000 | - | 150.000.000 | - |
| 10/01 | CT-03 | - | - | 20.000.000 | - | 170.000.000 | - |
| 15/01 | CT-04 | 1331 | - | 30.000.000 | - | 200.000.000 | - |
| - | CT-05 | Thuế GTGT được miễn giảm cho mặt hàng D | 1331 | 40.000.000 | - | 240.000.000 | - |
| - | - | Cộng số phát sinh | - | 240.000.000 | - | - | - |
| - | - | Số dư cuối kỳ | - | - | - | 240.000.000 | - |

Kiểm tra: - + 240.000.000 - - = 240.000.000.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Sổ chi tiết thuế GTGT được miễn giảm (S63-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Ngày lấy từ đâu?
Lấy từ trường Ngày (posting_date). Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Số lấy từ đâu?
Lấy từ trường Số (voucher_number). Nguồn: Số của chứng từ. Xem mục 7.

#### Cột Khách hàng lấy từ đâu?
Lấy từ trường Khách hàng (partner_name). Nguồn: Tên khách hàng. Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy từ trường Diễn giải (description). Nguồn: Diễn giải của bút toán (description). Xem mục 7.

#### Cột TK đối ứng lấy từ đâu?
Lấy từ trường TK đối ứng (counterpart_account). Nguồn: Số tài khoản đối ứng. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-243)?
Mã tài khoản 133 được viết cứng trong logic lọc dữ liệu báo cáo Sổ chi tiết thuế GTGT được miễn giảm. Hệ thống không thể lấy dữ liệu từ các tài khoản thuế GTGT khác nếu cấu hình thay đổi. Xem mục 13.

#### Vì sao số dư đầu kỳ của báo cáo S63-DN khác với số dư đầu kỳ của sổ cái?
Hệ thống tính toán số dư đầu kỳ dựa trên các bút toán có ngày nhỏ hơn ngày bắt đầu (date_from).

#### Vì sao báo cáo thiếu dòng số dư cuối kỳ?
Hệ thống chưa có logic tính toán số dư cuối kỳ trong đoạn mã hiện tại.

#### Vì sao số phát sinh trong báo cáo S63-DN khác với số phát sinh trong sổ cái?
Vì sao báo cáo lấy các bút toán trong khoảng thời gian từ date_from đến date_to. Các quy tắc ngày cho số dư đầu kỳ và số phát sinh đều dựa trên điều kiện ngày nhỏ lơn hơn ngày bắt đầu.

#### Vì sao báo cáo S63-DN không có dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-243 | Mã tài khoản 133 được viết cứng trong logic lọc dữ liệu báo cáo Sổ chi tiết thuế GTGT được miễn giảm | Hệ thống không thể lấy dữ liệu từ các tài khoản thuế GTGT khác nếu cấu hình thay đổi | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
