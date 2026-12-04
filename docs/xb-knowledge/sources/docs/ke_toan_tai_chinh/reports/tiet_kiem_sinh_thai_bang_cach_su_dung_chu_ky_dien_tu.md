---
title: Tiết kiệm sinh thái bằng cách sử dụng chữ ký điện tử
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_sign:sign_report_green_savings_action
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Tiết kiệm sinh thái bằng cách sử dụng chữ ký điện tử

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Tiết kiệm sinh thái bằng cách sử dụng chữ ký điện tử được sử dụng để theo dõi và định lượng lợi ích môi trường từ việc áp dụng chữ ký điện tử trong quy trình nghiệp vụ. Bộ phận quản lý hoặc bộ phận kế toán sử dụng báo cáo này để đánh giá khối lượng giấy tờ được cắt giảm. Dữ liệu báo cáo được tổng hợp từ các chứng từ có sử dụng chữ ký điện tử.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: [?]. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:

- Dữ liệu được trích xuất từ mẫu Ký duyệt.
- Hệ thống duyệt qua danh sách các mẫu ký duyệt để tạo dòng cho báo cáo.
- Nội dung hiển thị được điều kiện hóa dựa trên loại báo cáo (`report_type`) để quyết định hiển thị khung chứa báo cáo cho định dạng HTML hoặc PDF.
- Các dòng dữ liệu được lọc dựa trên cấu hình của mẫu ký duyệt.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo Tiết kiệm sinh thái bằng cách sử dụng chữ ký điện tử được trình bày theo cấu trúc mẫu in chuẩn của hệ thống.

#### Phần đầu
Phần đầu của báo cáo bao gồm các hàng tiêu đề cột và các ô gộp để phân loại nhóm dữ liệu.

#### Phần thân
Phần thân báo cáo hiển thị danh sách các chứng từ được chọn. Thứ tự hiển thị của các dòng tuân theo thứ tự của chứng từ được chọn.

#### Phần cuối
Chưa xác định [?].

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Báo cáo Tiết kiệm sinh thái bằng cách sử dụng chữ ký điện tử

Báo cáo này hiển thị thông tin về việc tiết kiệm sinh thái thông qua việc sử dụng chữ ký điện tử.

#### Xem trực tiếp trên màn hình
Báo cáo hiển thị nội dung dựa trên loại báo cáo được chọn.

#### In PDF và Xuất Excel
Báo cáo hiển thị nội dung dựa trên mẫu in được định nghĩa cho loại báo cáo này.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng vì hệ thống không định nghĩa dòng tổng cho loại báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
