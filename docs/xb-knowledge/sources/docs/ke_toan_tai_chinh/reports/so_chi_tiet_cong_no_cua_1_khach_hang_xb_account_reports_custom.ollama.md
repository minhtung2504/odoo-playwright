---
title: Sổ chi tiết công nợ của 1 khách hàng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:account.partner.ledger.wizard
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Sổ chi tiết công nợ của 1 khách hàng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → Sổ chi tiết công nợ của 1 khách hàng.
- Ai mở được: theo quyền xem mục cha.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết công nợ của 1 khách hàng được sử dụng để theo dõi biến động công nợ của từng đối tác trong một khoảng thời gian cụ thể. Nhân viên kế toán sử dụng báo cáo này để đối soát số dư và kiểm tra các bút toán phát sinh. Dữ liệu báo cáo được lấy từ các bút toán liên quan đến đối tác được chọn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → Sổ chi tiết công nợ của 1 khách hàng | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| Xem báo cáo trực tiếp | Xem báo cáo | Không kiểm tra | - |
| In PDF | Xem báo cáo | Không kiểm tra | - |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Từ ngày | Ngày 01 của tháng khi hệ thống khởi động lần cuối | Lọc dữ liệu theo ngày bắt đầu | Ảnh hưởng đến dòng phát sinh trong kỳ |
| Đến ngày | Hôm nay | Lọc dữ liệu theo ngày kết thúc | Ảnh hưởng đến dòng phát sinh trong kỳ |
| Tài khoản | - | Lọc dữ liệu theo loại tài khoản (tài sản phải thu, nợ phải trả, nợ ngắn hạn) | Ảnh hưởng đến dòng phát sinh và số dư cuối kỳ |
| Đối tác | - | Lọc dữ liệu theo đối tác | [?] |
| Công ty | Công ty đang chọn | Lọc dữ liệu theo công ty | [?] |
| Tài khoản phân tích | - | Lọc dữ liệu theo kế hoạch phân tích [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày với Tài khoản: Hệ thống lọc dữ liệu theo ngày bắt đầu và ngày kết thúc dựa trên loại tài khoản (tài sản phải thu, nợ phải trả, nợ ngắn hạn), ảnh hưởng đến cả dòng phát sinh và số dư cuối kỳ. Kiểm tra loại tài khoản đang chọn trước khi xác định khoảng thời gian.
*   Từ ngày và Đến ngày: Hệ thống lọc dữ liệu theo ngày bắt đầu và ngày kết thúc, ảnh hưởng đến các dòng phát sinh trong kỳ. Mặc định hệ thống lấy ngày bắt đầu là ngày 01 của tháng khi hệ thống khởi động lần cuối và ngày kết thúc là hôm nay.
*   Đối tác và Công ty: Hiện tại hệ thống chưa xác định [?] ảnh hưởng cụ thể của bộ lọc Đối tác và Công ty lên kết quả báo cáo. Kiểm tra lại quy định nghiệp vụ để dữ liệu hiển thị đúng đối tượng mong muốn.
*   Tài khoản phân tích: Hiện tại hệ thống chưa xác định [?] cách lọc dữ liệu theo kế hoạch phân tích và ảnh hưởng của nó đến báo cáo. Xác nhận lại quy trình phân tích để đảm bảo tính chính xác của dữ liệu.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán có liên quan đến đối tác dựa trên các thông tin: ngày, mã sổ nhật ký, tên bút toán, số xác nhận, mô tả, đối tác, số nợ, số có, dự án và mã tự do.
*   Hệ thống lọc dữ liệu dựa trên các tùy chọn từ bộ lọc của báo cáo (bao gồm khoảng ngày, công ty và các điều kiện khác từ `filter_options`).
*   Các dòng dữ liệu được phân loại thành: số dư đầu kỳ, tổng phát sinh trong kỳ và số dư cuối kỳ.
*   Các dòng dữ liệu không thuộc ba loại trên sẽ được đánh số thứ tự và hiển thị dưới dạng dòng chi tiết.
*   Dữ liệu được lấy từ hàm `_get_report_data_from_options` dựa trên các tùy chọn người dùng chọn. [Code]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ chi tiết công nợ của 1 khách hàng hiển thị dữ liệu chi tiết các bút toán phát sinh của đối tác.

Báo cáo được chia thành các nhóm dòng dựa trên loại dữ liệu:
- Số dư đầu kỳ: Hiển thị số dư tại thời điểm bắt đầu.
- Phát sinh trong kỳ: Hiển thị các bút toán chi tiết phát sinh trong khoảng thời gian lọc.
- Tổng cộng trong kỳ: Hiển thị tổng hợp số liệu phát sinh.
- Số dư cuối kỳ: Hiển thị số dư tại thời điểm kết thúc.

Các dòng dữ liệu được sắp xếp theo thứ tự: Số dư đầu kỳ, các dòng phát sinh, Tổng cộng trong kỳ và Số dư cuối kỳ.

Các dòng thuộc loại Số dư đầu kỳ, Tổng cộng trong kỳ và Số dư cuối kỳ được định dạng in đậm để phân biệt với các dòng phát sinh thông thường.

Dòng tổng nằm ở vị trí Tổng cộng trong kỳ và Số dư cuối kỳ tùy thuộc vào loại dữ liệu của dòng đó.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Date | `date` | [?] | [?] | [?] | [?] |
| Mã ct | Code | `journal_code` | Mã của sổ nhật ký. | Lấy từ dữ liệu dòng. | Mã sổ nhật ký (journal_code) | [Code] |
| Số | Number | `move_name` | [?] | [?] | [?] | [?] |
| Số xác thực | Serial No | `confirm_number` | Số xác thực của bút toán. | Lấy từ dữ liệu dòng. | Số xác thực của bút toán (confirm_number) | [Code] |
| Diễn giải | Description | `description` | Cho biết nội dung diễn giải của bút toán. | Lấy từ trường tên của bút toán. | Diễn giải của bút toán (description) | [Code] |
| Tk đối ứng | Counterpart account | `counterpart` | Cho biết tài khoản đối ứng của bút toán. | Lấy từ trường tài khoản đối ứng. | Tài khoản đối ứng (counterpart) | [Code] |
| PS Nợ | Debit | `debit` | Cho biết số tiền bên Nợ của bút toán. | Lấy từ trường số tiền bên Nợ. | Số tiền bên Nợ (debit) | [Code] |
| PS có | Credit | `credit` | Cho biết số tiền bên Có của bút toán. | Lấy từ trường số tiền bên Có. | Số tiền bên Có (credit) | [Code] |
| Vụ việc | Business plan | `project` | Cho biết dự án hoặc vụ việc liên quan. | Lấy từ dữ liệu dòng báo cáo. | Vụ việc (project) | [Code] |
| Mã tự do | Free code | `free_code` | Cho biết mã tự do. | Lấy từ dữ liệu dòng báo cáo. | Mã tự do (free_code) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được lấy từ dữ liệu loại `opening`.
Số dư cuối kỳ được lấy từ dữ liệu loại `closing`.
Dòng tổng được lấy từ dữ liệu loại `period_total`.

Hệ thống không có quy tắc làm tròn riêng cho các dòng này.
Hệ thống không có quy tắc ngày riêng cho các dòng này.

## 9. Ví dụ
Truy cập báo cáo qua đường dẫn: Kế toán → Báo cáo → Báo cáo đối tác → Sổ chi tiết công nợ của 1 khách hàng.

Nhấn nút View Report để xem báo cáo trực tiếp trên màn hình hoặc xuất file PDF.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Ngày | Mã ct | Số | Số xác thực | Diễn giải | Tk đối ứng | PS Nợ | PS có | Vụ việc | Mã tự do |
|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | J001 | JV/001 | 12345 | Thanh toán nợ | 1111 | 1000 | - | Dự án A | FC01 |
| 02/01/2024 | J001 | JV/002 | 67890 | Thu tiền khách | 1111 | - | 2000 | Dự án B | FC02 |
| 03/01/2024 | J002 | JV/003 | 11111 | Chi phí vận hành | 2222 | 500 | - | Dự án A | FC03 |

Kiểm tra phép tính:
1000 + 0 = 1000
0 + 2000 = 2000
500 + 0 = 500

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Có thể mở chứng từ gốc từ dòng báo cáo. [Code]

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → Sổ chi tiết công nợ của 1 khách hàng | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột PS Nợ lấy từ đâu?
Lấy từ trường số tiền bên Nợ. Nguồn: Số tiền bên Nợ (debit). Xem mục 7.

#### Cột PS có lấy từ đâu?
Lấy từ trường số tiền bên Có. Nguồn: Số tiền bên Có (credit). Xem mục 7.

#### Cột Mã ct lấy từ đâu?
Lấy từ dữ liệu dòng. Nguồn: Mã sổ nhật ký. Xem mục 7.

#### Cột Số xác thực lấy từ đâu?
Lấy từ dữ liệu dòng. Nguồn: Số xác thực của bút toán. Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy từ trường tên của bút toán. Nguồn: Diễn giải của bút toán (description). Xem mục 7.

#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh trong kỳ. Mặc định: Ngày 01 của tháng khi hệ thống khởi động lần cuối. Xem mục 4.

#### Bộ lọc Đến ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh trong kỳ. Mặc định: Hôm nay. Xem mục 4.

#### Bộ lọc Tài khoản ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và số dư cuối kỳ. Xem mục 4.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-261)?
Hệ thống lấy dữ liệu báo cáo bỏ qua quyền truy cập của người dùng. Người dùng có thể xem được dữ liệu tài khoản không thuộc quyền quản lý của họ. Xem mục 13.

#### Vì sao báo cáo thiếu dòng phát sinh trong kỳ?
Hệ thống lọc dữ liệu theo ngày bắt đầu và ngày kết thúc dựa trên loại tài khoản (tài sản phải thu, nợ phải trả, các loại nợ ngắn hạn). Kiểm tra loại tài khoản đang chọn trước khi xác định khoảng thời gian.

#### Vì sao số dư cuối kỳ khác số dư hiện tại?
Số dư cuối kỳ được lấy từ dữ liệu loại closing. Kiểm tra cấu hình loại tài khoản để đảm bảo dữ liệu hiển thị đúng.

#### Vì sao dòng tổng không khớp với số dư cuối kỳ?
Dòng tổng được lấy từ dữ liệu loại period_total trong khi số dư cuối kỳ được lấy từ dữ liệu loại closing. Kiểm tra lại quy trình tính toán số dư.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-261 | Hệ thống lấy dữ liệu báo cáo bỏ qua quyền truy cập của người dùng | Người dùng có thể xem được dữ liệu tài khoản không thuộc quyền quản lý của họ | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
