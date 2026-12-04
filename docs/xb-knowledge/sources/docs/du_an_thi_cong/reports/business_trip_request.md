---
title: Business Trip Request
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_project_audit:action_print_business_trip_request
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Business Trip Request

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.0.17, source đọc được 17.0.1.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Đề xuất đi công tác được sử dụng để quản lý và theo dõi các yêu cầu đi công tác của nhân viên trong dự án. Bộ phận quản lý dự án và nhân sự sử dụng báo cáo này để kiểm soát danh sách người lao động, phương tiện di chuyển và nơi lưu trú. Dữ liệu được trích xuất từ các bản ghi Đề xuất đi công tác.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu business_trip_request.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được trích xuất từ dữ liệu của mẫu in `Business Trip Request`.

*   Dữ liệu được lấy từ mẫu Kế hoạch kiểm toán.
*   Vòng lặp sinh dòng dựa trên danh sách người kiểm tra (`auditor_ids`) của kế hoạch kiểm toán.
*   Mỗi kế hoạch kiểm toán được chọn sẽ sinh ra số dòng tương ứng với số lượng người kiểm tra trong danh sách.
*   Chưa xác định [?] các điều kiện ẩn/hiện hoặc lọc dòng con trong mẫu in.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp để định danh thông tin chung của phiếu đề xuất. Các thông tin hiển thị bao gồm:
- PHIẾU ĐỀ XUẤT ĐI CÔNG TÁC
- Mã hiệu: QĐ-HC-02-BM
- Ngày ban hành
- Số trang
- Người đề xuất
- Phương tiện đi lại đề xuất (bao gồm các tùy chọn: Tự túc, Tàu hỏa, Máy bay, Khác)
- Nơi lưu trú đề xuất (bao gồm các tùy chọn: Tự túc, Khách sạn, Cơ sở của Tổng công ty/Công trình)
- Danh sách người lao động đi công tác

#### Phần thân
Phần thân báo cáo hiển thị danh sách người lao động đi công tác. Dữ liệu được hiển thị theo thứ tự của các bản ghi được chọn. Báo cáo gồm 4 cột:
- STT
- Họ tên
- Chức danh
- Phòng/Ban

#### Phần cuối
Chưa xác định [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `index + 1` | Số thứ tự của người đi công tác. | Lấy giá trị index + 1. | Số thứ tự (index + 1) | [Code] |
| Họ tên | - | `auditor.name or ''` | Họ tên của người đi công tác. | Lấy giá trị auditor.name hoặc chuỗi rỗng. | Họ tên (auditor.name) | [Code] |
| Chức danh | - | `auditor.employee_id.job_id.name or ''` | Chức danh của người đi công tác. | Lấy giá trị auditor.employee_id.job_id.name hoặc chuỗi rỗng. | Chức danh (auditor.employee_id.job_id.name) | [Code] |
| Phòng/Ban | - | `auditor.employee_id.department_id.name or ''` | Phòng/Ban công tác của người đi công tác. | Lấy giá trị auditor.employee_id.department_id.name hoặc chuỗi rỗng. | Phòng/Ban (auditor.employee_id.department_id.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Họ tên | Chức danh | Phòng/Ban |
|---|---|---|---|
| 1 | Nguyễn Văn A | Kỹ sư | Phòng Kỹ thuật |
| 2 | Trần Thị B | Quản lý dự án | Phòng Dự án |
| 3 | Lê Văn C | Giám sát | Phòng Thi công |

Phép tính kiểm tra:
1 + 1 = 2 (Số thứ tự của người đi công tác)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy giá trị index + 1. Nguồn: Số thứ tự (index + 1). Xem mục 7.

#### Cột Họ tên lấy từ đâu?
Lấy giá trị auditor.name hoặc chuỗi rỗng. Nguồn: Họ tên. Xem mục 7.

#### Cột Chức danh lấy từ đâu?
Lấy giá trị auditor.employee_id.job_id.name hoặc chuỗi rỗng. Nguồn: Chức danh. Xem mục 7.

#### Cột Phòng/Ban lấy từ đâu?
Lấy giá trị auditor.employee_id.department_id.name hoặc chuỗi rỗng. Nguồn: Phòng/Ban. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
