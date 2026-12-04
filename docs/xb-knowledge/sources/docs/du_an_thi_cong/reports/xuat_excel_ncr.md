---
title: Xuất Excel NCR
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_audit:project_audit_ncr_xlsx_action_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Xuất Excel NCR

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.0.49, source đọc được 17.0.1.0.45; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Xuất Excel NCR được sử dụng để trích xuất dữ liệu báo cáo sự không phù hợp (Non-Conformance Report) ra định dạng Excel. Nhân viên quản lý chất lượng hoặc quản lý dự án sử dụng báo cáo này để lưu trữ và gửi báo cáo sự không phù hợp theo quy định của dự án. Dữ liệu báo cáo được lấy từ các chứng từ báo cáo sự không phù hợp (NCR).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu project_audit_ncr_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được trích xuất từ mô hình Báo cáo sự không phù hợp (NCR).
*   Hệ thống duyệt qua danh sách các tài liệu đính kèm của báo cáo để sinh ra các dòng dữ liệu tương ứng.
*   Các dòng dữ liệu được lọc dựa trên các khóa dữ liệu của báo cáo sự không phù hợp.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp để định danh thông tin chung của báo cáo sự không phù hợp (NCR). Các thông tin bao gồm:
- Dự án
- Ngày
- Số
- BÁO CÁO SỰ KHÔNG PHÙ HỢP (NCR)
- 1. 1.1 Mô tả sự không phù hợp (KPH)
- Hình ảnh theo phụ lục đính kèm (nếu có)
- Ký tên
- Tài liệu/dẫn chứng kèm theo (nếu có)
- 2. 2.1 Đề xuất phương án xử lý nhằm khắc phục sự KPH
- 2.2 Xử lý sự KPH: (Kết quả thực hiện)
- Hình ảnh theo phụ lục đính kèm (nếu có)
- 2.3 Phân tích nguyên nhân gốc rễ gây ra sự KPH
- 2.4 Đề nghị hành động phòng ngừa
- 2.5 Kiểm tra thực hiện
- 3. Xem xét hành động xử lý/phòng ngừa
- Đóng phiếu NCR
- Phòng Quản lý chất lượng

#### Phần thân
Phần thân báo cáo hiển thị danh sách các tài liệu/dẫn chứng kèm theo. Báo cáo hiển thị 2 cột:
- Cột 1: [?]
- Cột 2: Hình ảnh theo phụ lục đính kèm (nếu có)

Thứ tự dòng hiển thị theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 2) | - | `(evidence_attachment.name or '') + ((' (' + evidence_attachment.url + ')') if evidence_attachment.type == 'url' and evid` | Cho biết tên và đường dẫn của tài liệu/dẫn chứng kèm theo. | Lấy tên tài liệu (evidence_attachment.name). Nếu loại tài liệu là url và có đường dẫn thì cộng thêm đường dẫn trong ngoặc. | Tên và đường dẫn tài liệu (evidence_attachment.name, evidence_attachment.url, evidence_attachment.type) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Xuất Excel NCR

Báo cáo này hiển thị danh sách các tài liệu và dẫn chứng liên quan đến việc kiểm soát nội bộ (NCR). Người dùng có thể xem trực tiếp trên màn hình, in PDF hoặc xuất ra file Excel để phục vụ việc đối soát dữ liệu.

#### Các bộ lọc
Hệ thống cho phép lọc dữ liệu dựa trên các tiêu chí sau:
- Đầu kỳ: Chưa xác định [?]
- Dòng phát sinh: Chưa xác định [?]
- Dòng tổng: Chưa xác định [?]
- Cuối kỳ: Chưa xác định [?]
- Cột hiển thị: Chưa xác định [?]

#### So sánh các hình thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị danh sách tài liệu kèm theo các thông tin cơ bản.
- In PDF: Định dạng chuẩn để lưu trữ hồ sơ, hiển thị đầy đủ các cột trong báo cáo.
- Xuất Excel: Xuất dữ liệu ra file Excel để tính toán và xử lý dữ liệu thô. Các cột và điều kiện kiểm tra đồng nhất với báo cáo trên màn hình và PDF.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| (cột 2) |
|---|
| Tài liệu A (http://link.com) |
| Tài liệu B |
| Tài liệu C (http://link.com) |

Kiểm tra phép tính:
- Tài liệu A (http://link.com) + Tài liệu B = Tài liệu A (http://link.com) và Tài liệu B (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (cột 2) lấy từ đâu?
Lấy tên tài liệu (evidence_attachment.name). Nếu loại tài liệu là url và có đường dẫn thì cộng thêm đường dẫn trong ngoặc. Nguồn: Tên và đường dẫn tài liệu. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng số dư?
```json{

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
