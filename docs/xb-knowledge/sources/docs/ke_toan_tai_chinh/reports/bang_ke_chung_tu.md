---
title: Bảng kê chứng từ
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:statement_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng kê chứng từ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ (S42a-DN).
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê chứng từ được sử dụng để tổng hợp và liệt kê chi tiết các nghiệp vụ phát sinh trên các tài khoản kế toán trong một khoảng thời gian nhất định. Báo cáo này phục vụ cho kế toán viên và quản lý tài chính trong việc kiểm soát biến động số dư và đối chiếu dữ liệu. Dữ liệu báo cáo được trích xuất từ các bút toán phát sinh trên hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ (S42a-DN) | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Phân cấp tài khoản | không |
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Đối tác | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | có |
| Sổ nhật ký | có |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng bút toán (`move.line.views`).
*   Các dòng bút toán phải thuộc các tài khoản được chọn trong bộ lọc hoặc các tài khoản con của tài khoản đó (dựa trên mã tài khoản bắt đầu bằng mã của tài khoản cha).
*   Dòng bút toán phải có số tiền Nợ hoặc Có khác 0.
*   Dữ liệu được lọc theo khoảng ngày và các điều kiện khác từ cấu hình báo cáo (như loại tài khoản, công ty).
*   Các dòng bút toán không thỏa mãn điều kiện về tài khoản hoặc không có số dư Nợ/Có sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng kê chứng từ hiển thị danh sách các dòng phát sinh dựa trên các tài khoản được chọn. Báo cáo được chia thành các nhóm theo tài khoản và sắp xếp theo mã tài khoản.

Dòng tổng được hiển thị ở cuối báo cáo, tổng hợp các giá trị Nợ và Có của tất cả các tài khoản trong phạm vi lọc.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày CT | Move date | `date` | Ngày của bút toán. | Lấy từ trường date của bút toán. | Ngày của bút toán (account.move.line.date) | [Code] |
| Move Name | Move Name | `move_name` | Tên của bút toán. | Lấy từ trường name của bút toán. | Tên của bút toán (account.move.line.name) | [Code] |
| Số xác thực | Serial No | `confirm_number` | Số của sổ nhật ký. | Lấy từ trường code của sổ nhật ký. | Số của sổ nhật ký (journal.code) | [Code] |
| Mã | Partner Ref | `partner_ref` | Mã của đối tác. | Lấy từ trường ref của đối tác. | Mã của đối tác (partner.ref) | [Code] |
| Tên khách hàng | Partner Name | `partner_name` | Tên của đối tác liên quan đến bút toán. | Lấy từ trường tên của đối tác. | Tên khách hàng (partner_name) | [Code] |
| Diễn giải | Description | `narration` | Nội dung diễn giải của bút toán. | Lấy từ trường diễn giải. | Diễn giải (narration) | [Code] |
| Account Debit | Account Debit | `account_debit` | Số tiền ghi nợ. | Lấy từ trường số tiền ghi nợ. | Số tiền ghi nợ (account_debit) | [Code] |
| Account Credit | Account Credit | `account_credit` | Số tiền ghi có. | Lấy từ chỉ số tiền ghi có. | Số tiền ghi có (account_credit) | [Code] |
| PS Nợ | Debit | `debit` | Số tiền bên Nợ của bút toán. | Lấy giá trị từ trường debit của bút toán. | Số tiền Nợ (debit) | [Code] |
| PS có | Credit | `credit` | Số tiền bên Có của bút toán. | Lấy giá trị từ trường credit của bút toán. | Số tiền Có (credit) | [Code] |
| Ref | Ref | `ma_ct` | Số tham chiếu của đối tác. | Lấy giá trị từ trường ref của đối tác. | Số tham chiếu (ref) | [Code] |
| Vụ việc | Business Plan | `analytic_vv` | Tên vụ việc liên quan. | Lấy giá trị từ trường analytic_vv. | Vụ việc (analytic_vv) | [?] |
| Business Field | Business Field | `analytic_lv` | Cho biết trường kinh doanh. | Lấy từ trường analytic_lv. | Trường kinh doanh (analytic_lv) | [Code] |
| Business Unit | Business Unit | `analytic_hd` | Cho biết đơn vị kinh doanh. | Lấy từ trường analytic_hd. | Đơn vị kinh doanh (analytic_hd) | [Code] |
| Departments | Departments | `analytic_bp` | Cho biết phòng ban. | Lấy từ trường analytic_bp. | Phòng ban (analytic_bp) | [Code] |
| Revenue/Cost | Revenue/Cost | `analytic_dtcp` | Cho biết doanh thu/chi phí. | Lấy từ trường analytic_dtcp. | Doanh thu/chi phí (analytic_dtcp) | [Code] |
| Reference | Reference | `ma_ct_2` | Mã chứng từ. | Lấy từ trường mã chứng từ (ma_ct_2). | Mã chứng từ (ma_ct_2) | [Code] |
| Creator | Creator | `create_uid` | Người tạo. | Lấy từ trường người tạo (create_uid). | Người tạo (create_uid) | [Code] |
| Date Created | Date Created | `create_date` | Ngày tạo. | Lấy từ trường ngày tạo (create_date). | Ngày tạo (create_date) | [Code] |
| State | State | `parent_state` | Trạng thái. | Lấy từ trường trạng thái (parent_state). | Trạng thái (parent_state) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này có dòng tổng nhưng không có dòng số dư đầu kỳ và cuối kỳ.

Dòng tổng
*   Cách tính: Tổng cộng giá trị của các dòng phát sinh trong phạm vi lọc.
*   Công thức:
    *   Số tiền Nợ = Tổng (Số tiền Nợ) của các dòng phát sinh.
    *   Số tiền Có = Tổng (Số tiền Có) của các dòng phát sinh.
*   Quy tắc ngày: Dữ liệu được lọc dựa trên khoảng thời gian từ `Ngày bắt đầu` đến `Ngày kết thúc` được chọn trong bộ lọc báo cáo.
*   Quy tắc làm tròn: [?]

Số dư đầu kỳ
*   Không có dòng tổng riêng.

Số dư cuối kỳ
*   Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị danh sách các bút toán kế toán với các thông tin chi tiết về đối tác, diễn giải, số tiền và các trường thông tin kinh doanh liên quan.

Đường dẫn menu: Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ (S42-DN)

#### Cấu trúc báo cáo
Báo cáo hiển thị các thông tin sau:



#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo:

| Ngày CT | Move Name | Số xác thực | Mã | Tên khách hàng | Diễn giải | Account Debit | Account Credit | PS Nợ | PS có |
|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | Bill 001 | J001 | REF01 | Công ty A | Thanh toán hóa đơn | 1000 | 1000 | 1000 | 0 |
| 01/01/2024 | Bill 002 | J001 | REF02 | Công ty B | Nhận tiền mặt | 0 | 2000 | 0 | 2000 |

Kiểm tra phép tính: 1000 + 0 = 1000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ (S42a-DN) | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột PS Nợ lấy từ đâu?
Lấy giá trị từ trường debit của bút toán. Nguồn: Số tiền Nợ (debit). Xem mục 7.

#### Cột PS có lấy từ đâu?
Lấy giá trị từ trường credit của bút toán. Nguồn: Số tiền Có (credit). Xem mục 7.

#### Cột Ngày CT lấy từ đâu?
Lấy từ trường date của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Move Name lấy từ đâu?
Lấy từ trường name của bút toán. Nguồn: Tên của bút toán. Xem mục 7.

#### Cột Số xác thực lấy từ đâu?
Lấy từ trường code của sổ nhật ký. Nguồn: Số của sổ nhật ký. Xem mục 7.

#### Vì sao báo cáo không có dòng số dư đầu kỳ và cuối kỳ?
Báo cáo này không có dòng số dư đầu kỳ và cuối kỳ.

#### Vì sao dòng tổng của báo cáo khác với số dư cuối kỳ?
Dòng tổng được tính bằng tổng cộng giá trị của các dòng phát sinh trong phạm vi lọc, không phải số dư cuối kỳ.

#### Vì sao báo cáo thiếu dòng số dư đầu kỳ?
Bập cáo này không có dòng số dư đầu bình.

#### Vì sao dòng tổng của báo cáo khác với số dư cuối kỳ?
Dòng tổng được tính bằng tổng cộng lị giá trị của các dòng phát sinh trong phạm vi lọc, không lị các yếu tố khác.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
