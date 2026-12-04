---
title: Bảng kê chứng từ
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:statement_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng kê chứng từ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ (S42a-DN).
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê chứng từ được sử dụng để tổng hợp và đối chiếu số dư, phát sinh của các tài khoản kế toán trong một khoảng thời gian nhất định. Nhân viên kế toán sử dụng báo cáo này để kiểm tra sự biến động của các tài khoản đối ứng. Dữ liệu báo cáo được trích xuất từ các bút toán có phát sinh số dư Nợ hoặc Có trong các tài khoản được chọn và các tài khoản con của chúng. Báo cáo này tuân thủ mẫu biểu S42-DN.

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
Dữ liệu được đưa vào báo cáo bao gồm:

*   Dữ liệu được lấy từ các bút toán (move lines) thuộc các tài khoản được chọn và các tài khoản con của chúng.
*   Hệ thống lấy các tài khoản con dựa trên mã tài khoản có phần bắt đầu giống với mã của tài khoản gốc.
*   Các dòng dữ liệu phải thỏa mãn điều kiện có số dư Nợ hoặc Có khác 0.
*   Dữ liệu được lọc theo khoảng ngày và các điều kiện khác từ cấu hình báo cáo.
*   Dữ liệu được lọc theo các tài khoản được chọn trong bộ lọc báo cáo.
*   Các dòng không có số dư Nợ và Có đều bằng 0 đều bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng kê chứng từ hiển thị danh sách các tài khoản và các dòng phát sinh liên quan trong khoảng thời gian được chọn.

Báo cáo được chia thành các khối dữ liệu dựa trên mã tài khoản. Hệ thống lấy danh sách các tài khoản gốc từ bộ lọc, sau đó tự động tìm kiếm và bao gồm các tài khoản con có mã bắt đầu bằng mã của tài khoản gốc. Các dòng dữ liệu được nhóm theo tài khoản và sắp xếp theo thứ tự mã tài khoản.

Dòng tổng được hiển thị ở cuối báo cáo. Dòng tổng này tổng hợp giá trị Nợ và Có của tất cả các dòng phát sinh thuộc các tài khoản đã chọn trong khoảng thời gian lọc.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày CT | Move date | `date` | Ngày của bút toán. | Lấy từ trường ngày của bút toán. | Ngày của bút toán (date) | [Code] |
| Move Name | Move Name | `move_name` | Tên của bút toán. | Lấy từ trường tên của bút toán. | Tên của bút toán (name) | [Code] |
| Số xác thực | Serial No | `confirm_number` | Số xác thực của bút toán. | Lấy từ trường mã của sổ nhật ký. | Số của sổ nhật ký (serial_no) | [Code] |
| Mã | Partner Ref | `partner_ref` | Mã của đối tác. | Lấy từ trường mã của đối tác. | Mã của đối tác (partner_ref) | [Code] |
| Tên khách hàng | Partner Name | `partner_name` | Tên của đối tác. | Lấy từ trường tên của đối tác. | Tên của đối tác (name) | [Code] |
| Diễn giải | Description | `narration` | Diễn giải nội dung nghiệp vụ. | Lấy từ trường diễn giải (narration). | Diễn giải (narration) | [Code] |
| Account Debit | Account Debit | `account_debit` | Tài khoản nợ. | Lấy từ trường tài khoản nợ (account_debit). | Tài khoản nợ (account_debit) | [Code] |
| Account Credit | Account Credit | `account_credit` | Tài khoản có. | Lấy từ trường tài khoản có (account_credit). | Tài khoản có (account_credit) | [Code] |
| PS Nợ | Debit | `debit` | Số tiền nợ. | Lấy từ trường số tiền nợ (debit). | Số tiền nợ (debit) | [Code] |
| PS có | Credit | `credit` | Số tiền có. | Lấy từ trường số tiền có (credit). | Số tiền có (credit) | [Code] |
| Ref | Ref | `ma_ct` | Số tham chiếu của đối tác | Lấy từ trường tham chiếu của đối tác | Số tham chiếu của đối tác (partner_ref) | [Code] |
| Vụ việc | Business Plan | `analytic_vv` | Vụ việc liên quan | Chưa xác định [?] | Vụ việc (analytic_vv) | [?] |
| Business Field | Business Field | `analytic_lv` | Trường nghiệp vụ | Chưa xác định [?] | Trường nghiệp vụ (analytic_lv) | [?] |
| Business Unit | Business Unit | `analytic_hd` | Đơn vị kinh doanh | Chưa xác định [?] | Đơn vị kinh doanh (analytic_hd) | [?] |
| Departments | Departments | `analytic_bp` | Phòng ban | Chưa xác định [?] | Phòng ban (analytic_bp) | [?] |
| Revenue/Cost | Revenue/Cost | `analytic_dtcp` | Phân loại doanh thu hoặc chi phí | Lấy từ trường phân loại doanh thu/chi phí (analytic_dtcp) | Phân loại doanh thu/chi phí (analytic_dtcp) | [Code] |
| Reference | Reference | `ma_ct_2` | Số tham chiếu | Lấy từ trường số tham chiếu (ma_ct_2) | Số tham chiếu (ma_ct_2) | [Code] |
| Creator | Creator | `create_uid` | Người tạo | Lấy từ trường người tạo (create_uid) | Người tạo (create_uid) | [Code] |
| Date Created | Date Created | `create_date` | Ngày tạo | Lấy từ trường ngày tạo (create_date) | Ngày tạo (create_date) | [Code] |
| State | State | `parent_state` | Trạng thái | Lấy từ trường trạng thái (parent_state) | Trạng thái (parent_state) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Công thức tính: Tổng (Nợ) = Tổng các dòng phát sinh Nợ trong khoảng thời gian từ `Ngày bắt đầu` đến `Ngày kết thúc` của các tài khoản thuộc nhóm được chọn. Tổng (Có) = Tổng các dòng phát sinh Có trong khoảng thời gian từ `Ngày bắt đầu` đến `Ngày kết thúc` của các tài khoản thuộc nhóm được chọn.
Quy tắc làm tròn: Chưa xác định [?].
Quy tắc ngày: Dữ liệu được lọc theo khoảng thời gian từ `Ngày bắt đầu` đến `Ngày kết thúc` dựa trên trường ngày của các dòng bút toán.

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày CT | Move Name | Số xác thực | Mã | Tên khách hàng | Diễn giải | Account Debit | Account Credit | PS Nợ | PS có | Ref | Vụ việc | Business Field | Business Unit | Departments | Revenue/Cost | Reference | Creator | Date Created | State |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | Thanh toán hóa đơn A | SN001 | REF01 | Công ty A | Thanh toán đơn hàng | 112 | 131 | 1.000.000 | - | REF01 | - | - | - | - | Chi phí | REF01 | Admin | 01/01/2024 | Đã xác nhận |
| 02/01/2024 | Thu tiền hàng B | SN002 | REF02 | Công ty B | Thu tiền mặt | 111 | 131 | - | 2.000.000 | REF02 | - | - | - | - | Doanh thu | REF02 | Admin | 02/01/2024 | Đã xác nhận |
| 03/01/2024 | Chi phí vận chuyển | SN003 | REF03 | Công ty C | Chi phí gửi hàng | 642 | 111 | - | 500.000 | REF03 | - | - | - | - | Chi phí | REF03 | Admin | 03/01/2024 | Đã xác nhận |

Phép tính kiểm tra:
1.000.000 (PS Nợ) + 0 (PS có) = 1.000.000 (Tổng dòng 1)
0 (PS Nợ) + 2.000.000 (PS có) = 2.000.000 (Tổng dòng 2)
0 (PS Nợ) + 500.000 (PS có) = 500.000 (Tổng dòng 3)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ (S42a-DN) | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột PS Nợ lấy từ đâu?
Lấy từ trường số tiền nợ (debit). Nguồn: Số tiền nợ (debit). Xem mục 7.

#### Cột PS có lấy từ đâu?
Lấy từ trường số tiền có (credit). Nguồn: Số tiền có (credit). Xem mục 7.

#### Cột Ngày CT lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán (date). Xem mục 7.

#### Cột Move Name lấy từ đâu?
Lấy từ trường tên của bút toán. Nguồn: Tên của bút toán (name). Xem mục 7.

#### Cột Số xác thực lấy từ đâu?
Lấy từ trường mã của sổ nhật ký. Nguồn: Số của sổ nhật ký. Xem mục 7.

#### Vì sao số Tổng (Nợ) và Tổng (Có) trong báo cáo khác với số dư cuối kỳ?
Số Tổng (Nợ) và Tổng (Có) là tổng các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc. Số dư cuối kỳ không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng dữ liệu?
Dữ liệu được lọc theo khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc dựa trên trường ngày của các dòng bút toán.

#### Vì sao số Tổng (Nợ) và Tổng (Có) chỉ hiển thị các bút toán đã vào sổ?
Bộ lọc Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ đang được bật.

#### Vì sao báo cáo không hiển thị dữ liệu của các tài khoản thuộc nhóm được chọn?
Dữ liệu được lọc dựa trên trường ngày của các dòng bút toán trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
