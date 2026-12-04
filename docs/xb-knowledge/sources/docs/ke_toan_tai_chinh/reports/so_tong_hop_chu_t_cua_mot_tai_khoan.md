---
title: Sổ tổng hợp chữ T của một tài khoản
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:t.account.summary.wizard
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ tổng hợp chữ T của một tài khoản

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tài chính → Sổ tổng hợp chữ T của một tài khoản.
- Ai mở được: theo quyền xem mục cha.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ tổng hợp chữ T của một tài khoản được sử dụng để theo dõi biến động số dư và các bút toán phát sinh của một tài khoản kế toán cụ thể trong một khoảng thời gian xác định. Nhân viên kế toán sử dụng báo cáo này để kiểm tra chi tiết các dòng nghiệp vụ, đối chiếu số dư đầu kỳ, số phát sinh và số dư cuối kỳ. Dữ liệu báo cáo được trích xuất từ các bút toán của tài khoản trong phạm vi thời gian được chọn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Sổ tổng hợp chữ T của một tài khoản | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| Xem báo cáo trực tiếp | View Report | Không kiểm tra | - |
| In PDF | View Report | Ngày bắt đầu phải nhỏ hơn hoặc bằng ngày kết thúc | - |

> **Lưu ý:** Hệ thống yêu cầu chọn cả Ngày bắt đầu và Ngày kết thúc để hiển thị dữ liệu. Nếu thiếu một trong hai ngày hoặc Ngày bắt đầu lớn hơn Ngày kết thúc, báo cáo sẽ không hiển thị dòng dữ liệu nào.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Lọc bút toán | posted | Lọc theo trạng thái bút toán | Ảnh hưởng đến dòng phát sinh. |
| Ngày bắt đầu | Hôm nay | Lọc theo ngày bắt đầu | Ảnh hưởng đến dòng phát sinh. |
| Ngày kết thúc | Hôm nay | Lọc theo ngày kết thúc | Ảnh hưởng đến dòng phát sinh. |
| Báo cáo theo | account | Không lọc thêm | Ảnh hưởng đến cột hiển thị. |
| Đối tác | - | Không lọc thêm | Ảnh hưởng đến cột hiển thị. |
| Tài khoản | - | Lọc theo tài khoản | Ảnh hưởng đến dòng phát sinh. |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Lọc bút toán và Ngày bắt đầu/Ngày kết thúc: Khi chọn cả hai bộ lọc này, hệ thống sẽ lọc đồng thời trạng thái bút toán và khoảng thời gian phát sinh. Nếu không chọn đúng trạng thái hoặc sai khoảng ngày, dòng phát sinh sẽ không hiển thị. Cách tránh: Luôn kiểm tra trạng thái bút toán (ví dụ: Đã ghi sổ) trước khi chọn khoảng ngày.
*   Ngày bắt đầu và Ngày kết thúc: Nếu chọn ngày bắt đầu lớn hơn ngày kết thúc, hệ thống sẽ báo lỗi và không hiển thị dữ liệu. Cách tránh: Đảm bảo ngày bắt đầu luôn nhỏ hơn hoặc bằng ngày kết thúc.
*   Tài khoản và Ngày bắt đầu/Ngày kết thúc: Hệ thống lọc theo tài khoản và khoảng thời gian phát sinh. Nếu chọn tài khoản nhưng không chọn ngày, hoặc chọn ngày nhưng không chọn tài khoản, dữ liệu hiển thị có thể không đúng kỳ mong muốn. Cách tránh: Luôn chọn cả tài khoản và khoảng ngày để giới hạn dữ liệu phát sinh chính xác.
*   Báo cáo theo và Đối tác: Hai bộ lọc này chỉ ảnh hưởng đến cột hiển thị trên báo cáo, không lọc dòng phát sinh. Việc chọn hoặc không chọn sẽ thay đổi cách trình bày dữ liệu nhưng không làm thay đổi tổng số liệu phát sinh. Cách tránh: Xác định rõ mục tiêu xem báo cáo theo đối tác hay theo loại báo cáo trước khi chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán (Move Lines) thuộc các tài khoản được chọn trong bộ lọc.
*   Hệ thống lọc các dòng có ngày định khoản nằm trong khoảng từ ngày bắt đầu đến ngày kết thúc.
*   Dòng dữ liệu chỉ được bao gồm nếu thuộc về công ty hiện tại.
*   Nếu tùy chọn bao gồm tất cả bút toán hoặc bao gồm bút toán chưa ghi sổ không được chọn, hệ thống chỉ lấy các dòng có trạng thái đã ghi sổ (posted).
*   Dữ liệu được lọc dựa trên danh sách các tài khoản được chọn trong bộ lọc.
*   Dữ liệu chỉ được lấy khi cả ngày bắt đầu và ngày kết thúc đều được xác định và ngày bắt đầu nhỏ hơn hoặc bằng ngày kết thúc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ tổng hợp chữ T của một tài khoản hiển thị dữ liệu dựa trên các tài khoản được chọn trong khoảng thời gian quy định.

Báo cáo được chia thành các khối dữ liệu sau:
*   Số dư đầu kỳ: Hiển thị số dư của tài khoản tại thời điểm bắt đầu của khoảng thời gian lọc.
*   Các dòng phát sinh: Hiển thị các bút toán phát sinh trong khoảng thời gian lọc.
*   Số dư cuối kỳ: Hiển thị số dư của tài khoản tại thời điểm kết thúc của khoảng thời gian lọc.

Thứ tự sắp xếp của các dòng phát sinh được thực hiện theo mã tài khoản và tên tài khoản.

Dòng tổng được hiển thị ở cuối mỗi nhóm hoặc cuối báo cáo tùy thuộc vào cấu hình hiển thị của báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| TK Đối Ứng | Counterpart Code | `cp_code` | Mã tài khoản đối ứng. | Lấy từ trường ctp_account_code của bút toán. | Mã tài khoản đối ứng (ctp_account_code) | [Code] |
| Tên Tài Khoản | Counterpart Name | `cp_name` | Tên tài khoản đối ứng. | Lấy từ trường ctp_account_name của bút toán. | Tên tài khoản đối ứng (ctp_account_name) | [Code] |
| PS Nợ | Debit | `debit` | Số dư nợ. | Lấy từ trường debit của bút toán. | Số nợ (debit) | [Code] |
| PS có | Credit | `credit` | Số dư có. | Lấy từ trường credit của bút toán. | Số có (credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ của báo cáo được xác định dựa trên hàm `_get_init_balance` với các điều kiện lọc từ người dùng.

Số dư cuối kỳ được tính bằng cách cộng dồn các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc của các bút toán thuộc tài khoản được chọn.

Quy tắc ngày:
Hệ thống lấy khoảng thời gian từ trường Ngày bắt đầu và Ngày kết thúc. Nếu người dùng chọn một khóa thời gian cụ thể từ báo cáo, hệ thống tự động lấy phạm vi ngày tương ứng của khóa đó.

Quy tắc làm tròn:
Chưa xác định [?].

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| TK Đối Ứng | Counterpart Code | Mã tài khoản đối ứng | Mã tài khoản đối ứng. | Lấy từ trường ctp_account_code của bút toán. | Mã tài khoản đối ứng (ctp_account_code) | [Code] |
| Tên Tài Khoản | Counterpart Name | Tên tài khoản đối ứng | Tên tài khoản đối ứng. | Lấy từ trường ctp_account_name của bút toán. | Tên tài khoản đối ứng (ctp_account_name) | [Code] |
| PS Nợ | Debit | `debit` | Số dư nợ. | Lấy từ trường debit của bút toán. | Số nợ (debit) | [Code] |
| PS có | Credit | `credit` | Số dư có. | Lấy từ trường credit của bút toán. | Số có (credit) | [Code] |

| TK Đối Ứng | Tên Tài Khoản | PS Nợ | PS có |
|---|---|---|---|
| 111 | Tiền mặt | 100.000.000 | - |
| 112 | Tiền gửi ngân hàng | - | 50.000.000 |
| 131 | Phải thu khách hàng | 20.000.000 | 10.000.000 |

Kiểm tra phép tính:
100.000.000 (PS Nợ) + 0 (PS có) = 100.000.000 (Số dư)
0 (PS Nợ) + 50.000.000 (PS có) = 50.000.000 (Số dư)
20.000.000 (PS Nợ) + 10.000.000 (PS có) = 10.000.000 (Số dư)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Sổ tổng hợp chữ T của một tài khoản | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột PS Nợ lấy từ đâu?
Lấy từ trường debit của bút toán. Nguồn: Số nợ (debit). Xem mục 7.

#### Cột PS có lấy từ đâu?
Lấy từ trường credit của bút toán. Nguồn: Số có (credit). Xem mục 7.

#### Cột TK Đối Ứng lấy từ đâu?
Lấy từ trường ctp_account_code của bút toán. Nguồn: Mã tài khoản đối ứng. Xem mục 7.

#### Cột Tên Tài Khoản lấy từ đâu?
Lấy từ trường ctp_account_name của bút toán. Nguồn: Tên tài khoản đối ứng. Xem mục 7.

#### Bộ lọc Lọc bút toán ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh. Mặc định: posted. Xem mục 4.

#### Bộ lọc Ngày bắt đầu ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh. Mặc định: Hôm nay. Xem mục 4.

#### Bộ lọc Ngày kết thúc ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh. Mặc định: Hôm nay. Xem mục 4.

#### Vì sao báo cáo thiếu dòng phát sinh?
Hệ thống lọc đồng thời trạng thái bút toán và khoảng thời gian phát sinh. Kiểm tra trạng thái bút toán và khoảng ngày chọn lọc.

#### Vì sao số dư cuối kỳ khác với tổng phát sinh?
Số dư cuối kỳ được tính bằng cách cộng dồn các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc của các bút toán thuộc tài khoản được chọn.

#### Vì sao báo cáo hiển thị thiếu dữ liệu khi chọn cả Tài khoản và Ngày bắt đầu/Ngày kết thúc?
Hệ thống lọc theo tài khoản và khoảng thời gian phát sinh. Cần chọn cả tài khoản và khoảng ngày để giới hạn dữ liệu phát sinh chính xác.

#### Vì sao việc chọn Báo cáo theo và Đối tác không làm thay đổi tổng số liệu phát ứng?
Hai bộ lọc này chỉ ảnh hưởng đến cột hiển thị trên báo cáo, không lọc dòng phát sinh.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
