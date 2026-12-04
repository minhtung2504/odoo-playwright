---
title: 14. FORM_QĐTV_THEO ĐƠN NGHỈ VIỆC
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hr_reclassify:action_print_14_form_qdtv_theo_don_nghi_viec_template
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# 14. FORM_QĐTV_THEO ĐƠN NGHỈ VIỆC

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập Quyết định tuyển dụng/cho thôi việc dựa trên đơn xin nghỉ việc của nhân viên. Bộ phận Nhân sự sử dụng báo cáo này để chuẩn hóa quy trình hành chính nội bộ. Dữ liệu được trích xuất từ các chứng từ điều chỉnh nhân sự và thông tin nhân viên liên quan.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu 14_form_qdtv_theo_don_nghi_viec_template.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ chứng từ Phân loại nhân sự.
Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên cấu trúc mẫu in đã định nghĩa.
Các dòng trong báo cáo được hiển thị dựa trên các điều kiện xác định trong mẫu in.
Các dòng con được lọc dựa trên các điều kiện trong mẫu in.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Phần đầu của mẫu in bao gồm tiêu đề và các hàng tiêu đề cột, các ô gộp.

Phần thân của mẫu in được sinh ra từ vòng lặp dữ liệu. Báo cáo hiển thị các dòng dữ liệu theo thứ tự chứng từ được chọn.

Phần cuối của mẫu in bao gồm các dòng nội dung cố định và các thông tin ký duyệt.

Báo cáo gồm 3 nhóm tiêu đề gộp và 3 nhóm cột.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| CỘNG HOÀ XÃ HỘI CHỦ NGHĨA VIỆT NAMĐộc lập - Tự do - Hạnh phúc | - | `data['_object_'].employee_id.code ; data['_object_'].effective_date and data['_object_'].effective_date.strftime('%Y') o` | [?] | [?] | [?] | [?] |
| (ô 2,2) | - | `data['_object_'].start_date and data['_object_'].start_date.strftime('%d') or '' ; data['_object_'].start_date and data[` | [?] | [?] | [?] | [?] |
| Điều 1. | - | `data['_object_'].company_id.name or '' ; data['_object_'].employee_id.gender == 'male' and 'Ông' or 'Bà' ; data['_object` | [?] | [?] | [?] | [?] |
| Điều 2. | - | `data['_object_'].employee_id.gender == 'male' and 'Ông' or 'Bà' ; data['_object_'].employee_id.name or ''` | [?] | [?] | [?] | [?] |
| Điều 3. | - | `data['_object_'].employee_id.gender == 'male' and 'Ông' or 'Bà' ; data['_object_'].employee_id.name or ''` | Hiển thị danh xưng và tên nhân viên. | Nếu giới tính là nam thì hiển thị Ông, nếu nữ thì hiển thị Bà; lấy tên nhân viên (employee_id.name). | Danh xưng và tên nhân viên (employee_id.name) | [Code] |
| Nơi nhận:- Như Điều 3;- Lưu: P. QTNNL. | - | `data['_object_'].use_authorized_signatory and 'TỔNG GIÁM ĐỐC ỦY QUYỀN' or 'TỔNG GIÁM ĐỐC' ; data['_object_'].signer_id.n` | Hiển thị nơi nhận và lưu trữ. | Nếu sử dụng chữ ký ủy quyền thì hiển thị TỔNG GIÁM ĐỐC ỦY QUYỀN, nếu không thì hiển thị TỔNG GIÁM ĐỐC; lấy tên người ký (signer_id.n). | Nơi nhận và tên người ký (signer_id.n) | [Code] |
| TỔNG GIÁM ĐỐC | - | `(data['_object_'].company_id.name or '').upper()` | Hiển thị tên công ty. | Lấy tên công ty (company_id.name) và chuyển thành chữ hoa. | Tên công ty (company_id.name) | [Code] |
| (ô 8,0) | - | `data['_object_'].company_id.name or ''` | Hiển thị tên công ty. | Lấy tên công ty (company_id.name). | Tên công ty (company_id.name) | [Code] |
| (ô 9,0) | - | `data['_object_'].employee_id.gender == 'male' and 'Ông' or 'Bà' ; data['_object_'].employee_id.name or ''` | Cho biết danh xưng và tên nhân viên. | Lấy danh xưng Ông hoặc Bà dựa trên giới tính của nhân viên. Lấy tên nhân viên (employee_id.name). | Danh xưng và tên nhân viên (employee_id.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này được sử dụng để in Quyết định về việc kết thúc hợp đồng lao động dựa trên đơn nghỉ việc của nhân viên.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

#### Bảng cột theo vòng lặp

| Vị trí | Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|---|
| Bảng1/2/1 | Mã nhân viên (Code) | Code | `code` | Mã định danh của nhân viên | Lấy mã nhân viên từ dữ liệu dòng | Mã nhân viên (`employee_id.code`) |
| Bảng1/2/1 | Ngày có hiệu lực (Effective Date) | Effective Date | `effective_date` | Ngày quyết định có hiệu lực | Lấy ngày có hiệu lực từ dữ liệu dòng | Ngày có hiệu lực (`effective_date`) |
| Bảng1/2/2 | Ngày bắt đầu (Start Date) | Start Date | `start_date` | Ngày bắt đầu làm việc | Lấy ngày bắt đầu từ dữ liệu dòng | Ngày bắt đầu (`start_date`) |
| Bảng1/2/2 | Tháng bắt đầu (Start Month) | Start Month | `start_month` | Tháng bắt đầu làm việc | Lấy tháng từ ngày bắt đầu | Tháng bắt đầu (`start_date`) |
| Bảng1/2/2 | Năm bắt đầu (Start Year) | Start Year | `start_year` | Năm bắt đầu làm việc | Lấy năm từ ngày bắt đầu | Năm bắt đầu (`start_date`) |
| Bảng2/1/2 | Công ty (Company) | Company | `company_id.name` | Tên công ty | Lấy tên công ty từ dữ liệu dòng | Công ty (`company_id.name`) |
| Bảng2/1/2 | Danh xưng (Gender) | Gender | `gender` | Danh xưng của nhân viên | Nếu là nam hiển thị 'Ông', ngược lại 'Bà' | Danh xưng (`employee_id.gender`) |
| Bảng2/1/2 | Họ tên (Name) | Name | `employee_id.name` | Họ tên nhân viên | Lấy họ tên từ dữ liệu dòng | Họ tên (`employee_id.name`) |
| Bảng2/1/2 | Mã nhân viên (Code) | Code | `code` | Mã định danh của nhân viên | Lấy mã nhân viên từ dữ liệu dòng | Mã nhân viên (`employee_id.code`) |
| Bảng2/1/2 | Chức danh (Job Title) | Job Title | `current_job_id.name` | Tên chức danh hiện tại | Lấy tên chức danh từ dữ liệu dòng | Chức danh (`current_job_id.name`) |
| Bảng2/1/2 | Phòng ban (Department) | Department | `current_department_id.name` | Tên phòng ban hiện tại | Lấy tên phòng ban từ dữ liệu dòng | Phòng ban (`current_department_id.name`) |
| Bảng2/1/2 | Ngày ký hợp đồng đầu tiên (First Contract Date) | First Contract Date | `first_contract_date` | Ngày ký hợp đồng đầu tiên | Lấy ngày ký hợp đồng đầu tiên từ dữ liệu dòng | Ngày ký hợp đồng đầu tiên (`employee_id.first_contract_date`) |
| Bảng2/1/2 | Ngày có hiệu lực (Effective Date) | Effective Date | `effective_date` | Ngày quyết định có hiệu lực | Lấy ngày có hiệu lực từ dữ liệu dòng | Ngày có hiệu lực (`effective_date`) |
| Bảng2/2/2 | Danh xưng (Gender) | Gender | `gender` | Danh xưng của nhân viên | Nếu là nam hiển thị 'Ông', ngược lại 'Bà' | Danh xưng (`employee_id.gender`) |
| Bảng2/2/2 | Họ tên (Name) | Name | `employee_id.name` | Họ tên nhân viên | Lấy họ tên từ dữ liệu dòng | Họ tên (`employee_id.name`) |
| Bảng2/3/2 | Danh xưng (Gender) | Gender | `gender` | Danh xưng của nhân viên | Nếu là nam hiển thị 'Ông', ngược lại 'Bà' | Danh xưng (`employee_id.gender`) |
| Bảng2/3/2 | Họ tên (Name) | Name | `employee_id.name` | Họ tên nhân viên | Lấy họ tên từ dữ liệu dòng | Họ tên (`employee_id.name`) |
| Bảng3/1/2 | Chức danh ký (Signatory Title) | Signatory Title | `use_authorized_signatory` | Chức danh người ký | Nếu có ủy quyền hiển thị 'TỔNG GIÁM ĐỐC ỦY QUYỀN', ngược lại 'TỔNG GIÁM ĐỐC' | Chức danh ký (`use_authorized_signatory`) |
| Bảng3/1/2 | Người ký (Signer) | Signer | `signer_id.name` | Họ tên người ký | Lấy tên người ký từ dữ liệu dòng | Người ký (`signer_id.name`) |
| p/6/0 | Tên công ty (Company Name) | Company Name | `company_id.name` | Tên công ty | Lấy tên công ty từ dữ liệu dòng và viết hoa | Tên công ty (`company_id.name`) |
| p/8/0 | Tên công ty (Company Name) | Company Name | `company_id.name` | Tên công ty | Lấy tên công ty từ dữ liệu dòng | Tên công ty (`company_id.name`) |
| p/9/0 | Danh xưng (Gender) | Gender | `gender` | Danh xưng của nhân viên | Nếu là nam hiển thị 'Ông', ngược lại 'Bà' | Danh xưng (`employee_id.gender`) |
| p/9/0 | Họ tên (Name) | Name | `employee_id.name` | Họ tên nhân viên | Lấy họ tên từ dữ liệu dòng | Họ tên (`employee_id.name`) |

## 9. Ví dụ
| CỘNG HOÀ XÃ HỘI CHỦ NGHĨA VIỆT NAMĐộc lập - Tự do - Hạnh phúc | (ô 2,2) | Điều 1. | Điều 2. | Điều 3. | Nơi nhận:- Như Điều 3;- Lưu: P. QTNNL. | TỔNG GIÁM ĐỐC | (ô 8,0) | (ô 9,0) |
|---|---|---|---|---|---|---|---|---|
| [?] | [?] | [?] | [?] | Ông Nguyễn Văn A | TỔNG GIÁM ĐỐC | CÔNG TY ABC | CÔNG TY ABC | Ông Nguyễn Văn A |

Phép tính kiểm tra:
Ông Nguyễn Văn A (Điều 3) + Ông Nguyễn Văn A (ô 9,0) = Ông Nguyễn Văn A (không có phép tính số học do dữ liệu là chuỗi văn bản).

> **Lưu ý:** Các giá trị tại các ô CỘNG HOÀ XÃ HỘI CHỦ NGHĨA VIỆT NAMĐộc lập - Tự do - Hạnh phúc, (ô 2,2), Điều 1. và Điều 2. chưa xác định [?].

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Điều 3. lấy từ đâu?
Nếu giới tính là nam thì hiển thị Ông, nếu nữ thì hiển thị Bà; lấy tên nhân viên (employee_id.name). Nguồn: Danh xưng và tên nhân viên. Xem mục 7.

#### Cột Nơi nhận:- Như Điều 3;- Lưu: P. QTNNL. lấy từ đâu?
Nếu sử dụng chữ ký ủy quyền thì hiển thị TỔNG GIÁM ĐỐC ỦY QUYỀN, nếu không thì hiển thị TỔNG GIÁM ĐỐC; lấy tên người ký (signer_id.n). Nguồn: Nơi nhận và tên người ký. Xem mục 7.

#### Cột TỔNG GIÁM ĐỐC lấy từ đâu?
Lấy tên công ty (company_id.name) và chuyển thành chữ hoa. Nguồn: Tên công ty. Xem mục 7.

#### Cột (ô 8,0) lấy từ đâu?
Lấy tên công ty (company_id.name). Nguồn: Tên công ty. Xem mục 7.

#### Cột (ô 9,0) lấy từ đâu?
Lấy danh xưng Ông hoặc Bà dựa trên giới tính của nhân viên. Lấy tên nhân viên (employee_id.name). Nguồn: Danh xưng và tên nhân viên. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo này không có dòng tổng riêng.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
