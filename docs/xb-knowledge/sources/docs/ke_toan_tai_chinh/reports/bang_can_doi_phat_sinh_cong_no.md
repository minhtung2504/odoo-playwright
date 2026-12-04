---
title: Bảng cân đối phát sinh công nợ
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:balance.detail.report.wizard
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng cân đối phát sinh công nợ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh công nợ.
- Ai mở được: theo quyền xem mục cha.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối phát sinh công nợ được sử dụng để theo dõi chi tiết số dư và biến động công nợ của từng đối tác theo từng tài khoản kế toán và dự án (vụ việc). Báo cáo này phục vụ bộ phận Kế toán để đối chiếu số liệu công nợ thực tế với sổ sách. Dữ liệu được lấy từ các bút toán và số dư của các tài khoản kế toán có liên quan đến đối tác trong khoảng thời gian được chọn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh công nợ | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| Xem báo cáo trực tiếp | View report | Không kiểm tra | Hiển thị dữ liệu trực tiếp trên giao diện hệ thống. |
| In PDF | View report | Không kiểm tra | Xuất dữ liệu ra định dạng PDF dựa trên mẫu báo cáo đã định nghĩa. |
| Xuất Excel | View report | Không kiểm tra | Xuất dữ liệu ra định dạng Excel. Hệ thống chỉ gửi các bộ lọc và ID công ty để xây dựng lại các dòng dữ liệu khi xuất, nhằm đảm bảo hiệu suất khi xử lý lượng dữ liệu lớn (trên 10.000 dòng). |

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
*   Từ ngày và Đến ngày: Nếu chọn Từ ngày trước ngày hiện tại, hệ thống sẽ lọc dữ liệu trước ngày Từ ngày để tính toán số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian từ Từ ngày đến Đến ngày. Để tránh sai lệch, cần đảm bảo ngày Từ ngày luôn nhỏ hơn hoặc bằng ngày Đến ngày.
*   Từ ngày và Đến ngày (khi ngày Từ ngày lớn hơn ngày Đến ngày): Hệ thống sẽ báo lỗi và không cho phép thực hiện báo cáo. Cần kiểm tra lại lịch trình chọn ngày trước khi chạy báo cáo.
*   Từ ngày và Đến ngày (khi ngày Đến ngày chưa xác định [?]): Hệ thống lọc dữ liệu trước ngày Từ ngày và ảnh hưởng đến số dư đầu kỳ và dòng phát sinh trong khoảng thời gian từ Từ ngày đến Đến ngày. [?]

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán và các dòng phân bổ liên quan đến đối tác, tài khoản và kế hoạch phân tích.
*   Hệ thống lọc các dòng dựa trên các điều kiện: đối tác, tài khoản, và kế hoạch phân tích (vụ việc) được chọn trong bộ lọc.
*   Dữ liệu được trích xuất trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
*   Hệ thống lấy dữ liệu cho cả số dư đầu kỳ (trước ngày bắt đầu) và phát sinh trong kỳ (từ ngày bắt đầu đến ngày kết thúc) trong một truy vấn duy nhất.
*   Dữ liệu được nhóm theo đối tác, tài khoản và mã định danh của kế hoạch phân tích.
*   Các dòng không thuộc các đối tác, tài khoản hoặc kế hoạch phân tích được chọn trong bộ lọc sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng cân đối phát sinh công nợ hiển thị dữ liệu chi tiết cho từng đối tác, tài khoản và dự án (vụ việc).

Báo cáo được chia thành các khối dữ liệu chính sau:
*   Số dư đầu kỳ: Số dư Nợ/Có trước ngày bắt đầu chọn.
*   Phát sinh trong kỳ: Số dư Nợ/Có phát sinh trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
*   Số dư cuối kỳ: Số dư Nợ/Có tại thời điểm kết thúc.

Dữ liệu được sắp xếp và nhóm theo:
1.  Đối tác
2.  Tài khoản
3.  Dự án (vụ việc)

Mỗi dòng trong báo cáo đại diện cho một tổ hợp duy nhất của (Đối tác, Tài khoản, Dự án). Các dòng tổng được hiển thị tại các điểm kết thúc của mỗi nhóm đối tác hoặc tài khoản tùy theo cấu hình hiển thị.

> **Lưu ý:** Hệ thống sử dụng truy vấn đơn lẻ để lấy đồng thời cả số dư đầu kỳ, phát sinh và cuối kỳ nhằm tối ưu hiệu suất.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo hiển thị dữ liệu theo từng cặp (Đối tác, Tài khoản, Vụ việc). Mỗi dòng trong báo cáo bao gồm các thông tin sau:

Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên các bút toán phát sinh trước ngày bắt đầu. Hệ thống thực hiện truy vấn dữ liệu từ các bút toán và dòng mẫu (move lines) để xác định số dư tại thời điểm trước ngày chọn.

Phát sinh
Số phát sinh là tổng các bút toán phát sinh trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.

Số dư cuối kỳ
Số dư cuối kỳ được tính dựa trên các bút toán phát sinh trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.

Quy tắc tính toán
- Số dư đầu kỳ: Tổng hợp các bút toán có ngày trước ngày bắt đầu.
- Phát sinh: Tổng hợp các bút toán trong khoảng ngày bắt đầu đến ngày kết thúc.
- Số dư cuối kỳ: Tổng hợp các bút toán trong khoảng ngày bắt đầu đến ngày kết thúc.

> **Lưu ý:** Hệ thống sử dụng truy vấn đơn (single-pass query) kết hợp với hàm FILTER để tách biệt dữ liệu đầu kỳ và dữ liệu trong kỳ trong cùng một lần quét dữ liệu nhằm tối ưu hiệu suất.

Quy tắc ngày
- Hệ thống kiểm tra điều kiện ngày bắt đầu phải nhỏ hơn hoặc bằng ngày kết thúc. Nếu ngày bắt đầu lớn hơn ngày kết thúc, hệ thống sẽ báo lỗi.

Quy tắc làm tròn
Chưa xác định [?].

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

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

#### Vì sao số Phát sinh khác số dư cuối kỳ?
Số Phát sinh là tổng các bút toán trong khoảng ngày bắt đầu đến ngày kết thúc. Số dư cuối kỳ được tính dựa lừa dựa trên các bút toán trong khoảng ngày bắt đầu đến ngày kết thúc.

#### Vì sao báo cáo thiếu dòng?
Hệ thống lọc dữ liệu trước ngày Từ ngày để tính toán số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian từ Từ ngày đến Đến ngày.

#### Vì sao báo cáo báo lỗi khi chọn ngày?
Hệ thống kiểm tra điều kiện ngày bắt đầu phải nhỏ hơn hoặc bằng ngày kết thúc. Nếu ngày bắt đầu lớn hơn ngày kết thúc, hệ thống báo lỗi.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
