---
title: Bảng cân đối phát sinh công nợ
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:balance.detail.report.wizard
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng cân đối phát sinh công nợ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh công nợ.
- Ai mở được: theo quyền xem mục cha.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối phát sinh công nợ được sử dụng để theo dõi chi tiết số dư và biến động công nợ của từng đối tác theo từng tài khoản kế toán và dự án (vụ việc). Bộ phận kế toán sử dụng báo cáo này để đối chiếu số liệu công nợ thực tế với sổ sách. Dữ liệu báo cáo được tổng hợp từ các bút toán và số dư của các tài khoản kế toán liên quan đến công nợ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh công nợ | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| Xem báo cáo trực tiếp | View report | Không kiểm tra | Hiển thị trực tiếp trên giao diện hệ thống. |
| In PDF | View report | Không kiểm tra | Dữ liệu được tính toán và hiển thị qua mẫu báo cáo PDF. |
| Xuất Excel | View report | Không kiểm tra | Dữ liệu được tính toán lại dựa trên các bộ lọc và định dạng cho tệp Excel. |

> **Lưu ý:** Khi xuất file PDF hoặc Excel, hệ thống chỉ gửi các bộ lọc sang bước xuất file. Các dòng dữ liệu sẽ được tính toán lại tại thời điểm xuất để đảm bảo hiệu suất khi xử lý lượng dữ liệu lớn.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Từ ngày | Ngày 01 của tháng khi hệ thống khởi động lần cuối | Lọc dữ liệu trước ngày Từ ngày | Ảnh hưởng đến số dư đầu kỳ và dòng phát sinh trong khoảng thời gian từ ngày Từ ngày đến ngày Đến ngày. |
| Đến ngày | Hôm nay | [?] | [?] |
| Tài khoản | - | [?] | [?] |
| Đối tác | - | [?] | [?] |
| Công ty | Công ty đang chọn | [?] | [?] |
| Vụ việc | - | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày không khớp: Nếu chọn Từ ngày lớn hơn Đến ngày, hệ thống sẽ báo lỗi và không cho hiển thị báo cáo.
*   Từ ngày và Đến ngày với dữ liệu lịch sử: Khi chọn Từ ngày là ngày 01 của tháng khi hệ thống khởi động lần cuối, hệ thống lọc dữ liệu trước ngày này để tính Số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian từ Từ ngày đến Đến ngày.
*   Từ ngày và Đến ngày với dữ liệu hiện tại: Mặc định Đến ngày là hôm nay, nếu không chọn Từ ngày, hệ thống lấy dữ liệu từ ngày 01 của tháng khi hệ thống khởi động lần cuối đến hôm nay.
*   Từ ngày và Đến ngày với Tài khoản và Đối tác: Hệ thống lọc dữ liệu dựa trên sự kết hợp của cả bốn trường này. Cần kiểm tra kỹ các đối tác và tài khoản có phát sinh trong khoảng thời gian đã chọn hay không để tránh bỏ sót dữ liệu.
*   Từ ngày và Đến ngày với Công ty: Hệ thống lọc dữ liệu theo Công ty đang chọn và trong khoảng thời gian từ Từ ngày đến Đến ngày.

> **Lưu ý:** Các thông tin về ảnh hưởng của bộ lọc **Đến ngày**, **Tài khoản**, **Đối tác**, **Công ty** và **Vụ việc** khi kết hợp với nhau chưa được xác định [?].

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được trích xuất từ các bút toán và các dòng liên quan đến đối tác, tài khoản và kế toán phân tích.
*   Hệ thống lọc các dòng dựa trên các điều kiện: đối tác, tài khoản và kế toán phân tích (vụ việc).
*   Dữ liệu được lọc theo khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
*   Dữ liệu được lọc theo các công ty đang đăng nhập.
*   Dữ liệu được nhóm theo đối tác, tài khoản và mã định danh của kế toán phân tích (vụ việc).
*   Dữ liệu bao gồm số dư đầu kỳ (trước ngày bắt đầu), số phát sinh trong kỳ và số dư cuối kỳ.
*   Các dòng không thuộc các đối tác, tài khoản hoặc kế toán phân tích được chọn trong bộ lọc sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị thông tin chi tiết về số dư và biến động công nợ của từng đối tác, tài khoản và vụ việc (analytic_vv).

Báo cáo được chia thành các khối dữ liệu dựa trên tổ hợp của Đối tác, Tài khoản và Vụ việc. Mỗi dòng trong báo cáo đại diện cho một tổ hợp duy nhất của ba thành phần này.

Các thông tin hiển thị cho mỗi dòng bao gồm:
*   Số dư Nợ/Có đầu kỳ (trước ngày bắt đầu).
*   Số phát sinh Nợ/Có trong kỳ.
*   Số dư Nợ/Có cuối kỳ.

Thứ tự sắp xếp và nhóm dữ liệu được thực hiện dựa trên các trường:
1.  Đối tác
2.  Tài khoản
3.  Vụ việc

Dòng tổng được hiển thị tại cuối mỗi nhóm tổ hợp để tổng hợp dữ liệu cho đối tác, tài khoản và vụ việc tương ứng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên các bút toán phát sinh trước Ngày bắt đầu. Hệ thống thực hiện truy vấn gộp để lấy dữ liệu từ các bút toán liên quan đến đối tác, tài khoản và kế hoạch phân tích trong khoảng thời gian trước Ngày bắt đầu.

Phát sinh nợ / có
Số liệu phát sinh được tính dựa trên các bút toán trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc. Hệ thống lọc dữ liệu dựa trên các điều kiện về đối tác, tài khoản và kế hoạch phân tích được chọn trong bộ lọc.

Số dư cuối kỳ
Số dư cuối kỳ được tính dựa trên các bút toán phát sinh từ trước Ngày bắt đầu đến Ngày kết thúc. Hệ thống sử dụng truy vấn gộp để lấy dữ liệu trong khoảng thời gian này.

Quy tắc làm tròn
Chưa xác định [?].

Quy tắc ngày
Hệ thống kiểm tra điều kiện Ngày bắt đầu phải nhỏ hơn hoặc bằng Ngày kết thúc. Nếu Ngày bắt đầu lớn hơn Ngày kết thúc, hệ thống sẽ báo lỗi.

## 9. Ví dụ
Báo cáo này hiển thị chi tiết số dư và biến động công nợ của các đối tượng trong kỳ.

Đường dẫn menu: Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh công nợ

Cách xem báo cáo:
1. Chọn khoảng thời gian cần xem.
2. Nhấn nút Xem báo cáo.
3. Hệ thống hiển thị dữ liệu trên màn hình và cho phép xuất file PDF.

### Xem báo cáo trên màn hình
Báo cáo hiển thị danh sách các dòng phát sinh và số dư cuối kỳ. Các cột hiển thị bao gồm:
- Số dư đầu kỳ
- Số phát sinh trong kỳ
- Số dư cuối kỳ

### Xem báo cáo qua PDF
Báo cáo xuất ra file PDF hiển thị đầy đủ các cột dữ liệu tương ứng với các loại nghiệp vụ.

### Ví dụ số liệu minh họa
Ví dụ về cách tính toán các cột trong báo cáo dựa trên dữ liệu giả định.

| Số dư đầu kỳ | Số phát sinh | Số dư cuối kỳ |
| :--- | :--- | :--- |
| 100.000.000 | 50.000.000 | 150.000.000 |
| 200.000.000 | -100.000.000 | 100.000.000 |
| 0 | 30.000.000 | 30.000.000 |

Kiểm tra phép tính:
Số dư đầu kỳ + Số phát sinh = Số dư cuối kỳ

> **Lưu ý:** Các giá trị trên là số liệu minh họa để kiểm tra logic hiển thị của báo cáo.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh công nợ | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ và dòng phát sinh trong khoảng thời gian từ ngày Từ ngày đến ngày Đến ngày. Mặc định: Ngày 01 của tháng khi hệ thống khởi động lần cuối. Xem mục 4.

#### Vì sao báo cáo thiếu dữ liệu phát sinh trong khoảng thời gian đã chọn?
Hệ thống lọc dữ liệu dựa trên sự kết hợp của cả bốn trường Tài khoản, Đối tác, Công ty và Từ ngày đến Đến ngày. Người dùng cần kiểm tra các đối tác và tài khoản có phát sinh trong khoảng thời gian đã chọn để tránh bỏ sót dữ liệu.

#### Vì sao số dư đầu kỳ của báo cáo không khớp với dữ liệu thực tế?
Số dư đầu kỳ được tính dựa trên các bút toán phát sinh trước Ngày bắt đầu. Hệ thống thực hiện truy vấn gộp để lấy dữ liệu từ các bút toán liên quan đến đối tác, tài khoản và kế hoạch phân tích trong khoảng thời gian trước Ngày bắt đầu.

#### Vì sao báo cáo không hiển thị khi chọn Từ ngày lớn hơn Đến ngày?
Hường hệ thống kiểm tra điều kiện Ngày bắt đầu phải nhỏ hơn hoặc bằng Ngày kết thúc. Nếu Ngày bắt đầu lớn hơn Ngày kết thúc, hệ thống sẽ báo lỗi.

#### Vì sao số dư cuối kỳ của báo cáo khác với số dư hiện tại?
Số dư cuối kỳ được tính dựa trên các bút toán phát sinh từ trước Ngày bắt đầu đến Ngày kết thúc. Hệ thống sử dụng truy vấn gộp để lấy dữ liệu trong khoảng thời gian này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
