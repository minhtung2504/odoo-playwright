---
title: Business Trip Request
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_project_audit:action_print_business_trip_request
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Business Trip Request

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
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
*   Báo cáo được in từ mẫu của loại chứng từ Kế hoạch kiểm toán.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên danh sách người kiểm toán được chỉ định trong chứng từ.
*   Các dòng con trong danh sách người lao động đi công tác được hiển thị dựa trên danh sách người kiểm toán.
*   Các trường thông tin như Ghi chú, Năm tạo, và các thông tin liên quan đến dự án, ngày bắt đầu, ngày kết thúc được hiển thị dựa trên dữ liệu của chứng từ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp để định danh thông tin chung của phiếu đề xuất đi công tác. Các thông tin bao gồm:
- Mã hiệu: QĐ-HC-02-BM
- Ngày ban hành
- Số trang
- Người đề xuất
- Phương tiện đi lại đề xuất (bao gồm các lựa chọn Tự túc, Tàu hỏa, Máy bay, Khác)
- Nơi lưu trú đề xuất (bao gồm các lựa chọn Tự túc, Khách sạn, Cơ sở của Tổng công ty/Công trình)
- Danh sách người lao động đi công tác

#### Phần thân
Phần thân báo cáo hiển thị danh sách người lao động đi công tác dựa trên danh sách người kiểm tra được chọn. Báo cáo hiển thị 4 cột:
1. STT
2. Họ tên
3. Chức danh
4. Phòng/Ban

Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `index + 1` | Số thứ tự của người đi công tác. | Lấy giá trị index + 1. | Số thứ tự (index + 1) | [Code] |
| Họ tên | - | `auditor.name or ''` | Họ tên của người đi công tác. | Lấy giá trị auditor.name hoặc chuỗi rỗng. | Họ tên (auditor.name) | [Code] |
| Chức danh | - | `auditor.employee_id.job_id.name or ''` | Chức danh của người đi công tác. | Lấy giá trị auditor.employee_id.job_id.name hoặc chuỗi rỗng. | Chức danh (auditor.employee_id.job_id.name) | [Code] |
| Phòng/Ban | - | `auditor.employee_id.department_id.name or ''` | Phòng/Ban của người đi công tác. | Lấy giá trị auditor.employee_id.department_id.name hoặc chuỗi rỗng. | Phòng/Ban (auditor.employee_id.department_id.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này hiển thị danh sách người lao động đi công tác dựa trên phiếu đề xuất đi công tác.

### Xem trực tiếp trên màn hình
Hệ thống hiển thị dữ liệu từ mẫu in Business Trip Request. Các thông tin hiển thị bao gồm:
- STT: Số thứ tự của người lao động trong danh sách.
- Họ tên: Tên của người lao động đi công tác.
- Chức danh: Chức danh của người lao động tại đơn vị.
- Phòng/Ban: Đơn vị công tác của người lao động.
- Ghi chú: Nội dung ghi chú bổ sung cho từng người.
- Năm: Năm phát sinh ngày tạo phiếu (hiển thị tại các cột tương ứng trong danh sách).

### Xuất Excel và In PDF
Báo cáo được xuất theo mẫu Business Trip Request với cấu trúc các cột như sau:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| STT | STT | `index + 1` | Số thứ tự | Lấy số thứ tự của dòng trong danh sách cộng thêm 1 | Số thứ tự (`index`) |
| Họ tên | Họ tên | `auditor.name` | Tên người lao động | Lấy tên của người lao động đi công tác | Tên người lao động (`auditor.name`) |
| Chức danh | Chức danh | `auditor.employee_id.job_id.name` | Chức danh công tác | Lấy tên chức danh từ hồ sơ nhân viên | Tên chức danh (`auditor.employee_id.job_id.name`) |
| Phòng/Ban | Phòng/Ban | `auditor.employee_id.department_id.name` | Đơn vị công tác | Lấy tên phòng ban từ hồ sơ nhân viên | Tên phòng ban (`auditor.employee_id.department_id.name`) |
| Ghi chú | Ghi chú | `data['_object_'].note` | Nội dung bổ sung | Lấy nội dung từ trường Ghi chú | Ghi chú (`data['_object_'].note`) |
| Năm | Năm | `data['_object_'].create_date.year` | Năm phát sinh | Lấy năm từ ngày tạo phiếu | Năm tạo (`data['_object_'].create_date.year`) |

> **Lưu ý:** Các cột hiển thị năm được lấy từ trường ngày tạo của phiếu đề xuất.

### So sánh các loại xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu theo cấu trúc mẫu in nhưng không có định dạng trang giấy.
- In PDF: Hiển thị đầy đủ các thông tin bao gồm: Mã hiệu (QĐ-HC-02-BM), Ngày ban hành, Người đề xuất, Phương tiện đi lại đề xuất, Nơi lưu trú đề xuất và Danh sách người lao động đi công tác.
- Xuất Excel: Hiển thị các cột dữ liệu tương tự như bản in PDF nhưng định dạng theo bảng tính.

### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Họ tên | Chức danh | Phòng/Ban |
|---|---|---|---|
| 1 | Nguyễn Văn A | Kỹ sư | Phòng Kỹ thuật |
| 2 | Trần Thị B | Quản lý dự án | Phòng Dự án |
| 3 | Lê Văn C | Nhân viên | Phòng Hành chính |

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

#### Vì sao báo cáo thiếu dòng?
Báo cáo hiển thị danh sách người lao động dựa trên phiếu đề xuất đi công tác đang chọn.

#### Vì sao báo cáo không có bộ lọc?
Hệ thống hiển thị dữ liệu từ mẫu in Business Trip Request dựa trên chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
