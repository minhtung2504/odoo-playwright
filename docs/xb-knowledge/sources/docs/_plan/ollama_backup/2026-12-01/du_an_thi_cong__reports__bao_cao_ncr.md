---
title: Báo cáo NCR
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_audit:project_audit_ncr_action_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo NCR

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.0.49, source đọc được 17.0.1.0.45; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo NCR được sử dụng để ghi nhận và theo dõi các sự không phù hợp phát sinh trong quá trình thực hiện dự án. Nhân viên quản lý chất lượng và các bên liên quan sử dụng báo cáo này để quản lý các hành động khắc phục và phòng ngừa. Dữ liệu báo cáo được lấy từ chứng từ Báo cáo sự không phù hợp (NCR).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu project_audit_ncr_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo NCR được trích xuất từ dữ liệu của mẫu báo cáo sự không phù hợp (NCR). Hệ thống thực hiện vòng lặp để lấy các tài liệu/dẫn chứng kèm theo từ mẫu báo cáo. Các dòng con trong báo cáo được lọc dựa trên điều kiện có nội dung đề xuất xử lý.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp để định danh thông tin chung của báo cáo NCR. Các thông tin hiển thị bao gồm:
- Dự án
- Ngày
- Số
- BÁO CÁO SỰ KHÔNG PHÙ HỢP (NCR)

#### Phần thân
Phần thân báo cáo hiển thị danh sách các tài liệu/dẫn chứng kèm theo. Các dòng được hiển thị dựa trên thứ tự của chứng từ được chọn.
Báo cáo hiển thị các thông tin sau cho mỗi dòng:
- Hình ảnh theo phụ lục đính kèm (nếu có)
- Tài liệu/dẫn chứng kèm theo (nếu có)

Các nội dung chi tiết khác bao gồm:
- 1.1 Mô tả sự không phù hợp (KPH)
- 2.1 Đề xuất phương án xử lý nhằm khắc phục sự KPH
- 2.2 Xử lý sự KPH: (Kết quả thực hiện)
- 2.3 Phân tích nguyên nhân gốc rễ gây ra sự KPH
- 2.4 Đề nghị hành động phòng ngừa
- 2.5 Kiểm tra thực hiện
- 3. Xem xét hành động xử lý/phòng ngừa
- đóng phiếu NCR
- Phòng Quản lý chất lượng

#### Phần cuối
Phần cuối báo cáo hiển thị các thông tin xác nhận và ký duyệt:
- Giám đốc Dự án: (Ký và ghi rõ họ tên)
- Ngày
- Ký tên:
- Ngày
- Đạt
- Không đạt

> **Lưu ý:** Các thông tin Đạt và Không đạt được hiển thị dựa trên kết quả kiểm tra của các ô xác nhận trong báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 2) | - | `(evidence_attachment.name or '') + ((' (' + evidence_attachment.url + ')') if evidence_attachment.type == 'url' and evid` | Cho biết tên và đường dẫn của tài liệu/dẫn chứng kèm theo. | Lấy tên tài liệu (evidence_attachment.name). Nếu loại tài liệu là url và có đường dẫn, nối thêm đường dẫn trong ngoặc đơn. | Tên và đường dẫn tài liệu (evidence_attachment.name, evidence_attachment.url, evidence_attachment.type) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Báo cáo NCR

Báo cáo NCR được sử dụng để kiểm tra các tài liệu và dẫn chứng liên quan đến dự án. Hệ thống hiển thị tên tài liệu và đường dẫn truy cập nếu tài liệu đó được định dạng là đường dẫn web.

#### Cách xem báo cáo
1. Truy cập vào menu Dự án & Thi công.
2. Chọn Báo cáo NCR.
3. Thiết lập các điều kiện lọc và nhấn nút xem báo cáo.



#### Ví dụ số liệu minh họa
Bảng sau hiển thị dữ liệu trong báo cáo với các loại tài liệu khác nhau.

| (cột 2) |
|---|
| Tài liệu A |
| Tài liệu B (http://link.com) |

Số liệu minh họa:
- Tài liệu A: "Tài liệu A" + "" = "Tài liệu A"
- Tài liệu B: "Tài liệu B" + " (http://link.com)" = "Tài liệu B (http://link.com)"

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (cột 2) lấy từ đâu?
Lấy tên tài liệu (evidence_attachment.name). Nếu loại tài liệu là url và có đường dẫn, nối thêm đường dẫn trong ngoặc đơn. Nguồn: Tên và đường dẫn tài liệu. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng và in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
