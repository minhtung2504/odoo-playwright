---
title: Báo cáo NCR
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_audit:project_audit_ncr_action_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Báo cáo NCR

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.0.49, source đọc được 17.0.1.0.45; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo NCR được sử dụng để ghi nhận và theo dõi các sự không phù hợp phát sinh trong quá trình thực hiện dự án. Nhân viên quản lý chất lượng và các bên liên quan sử dụng báo cáo này để đảm bảo các tiêu chuẩn kỹ thuật và quy trình được tuân thủ. Dữ liệu báo cáo được lấy từ các chứng từ báo cáo sự không phù hợp (NCR) trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu project_audit_ncr_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo NCR được trích xuất từ dữ liệu của mẫu Báo cáo NCR.
Hệ thống duyệt qua danh sách các tài liệu đính kèm của báo cáo để sinh ra các dòng hiển thị trong phần Tài liệu/dẫn chứng kèm theo (nếu có).
Các dòng con được lọc dựa trên điều kiện có nội dung đề xuất trong danh sách các dòng của báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo NCR được thiết kế để trình bày thông tin chi tiết về các sự không phù hợp trong quá trình kiểm soát dự án.

#### Phần đầu
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp để định danh thông tin chung của báo cáo:
- Dự án:
- Ngày:
- Số:
- BÁO CÁO SỰ KHÔNG PHÙ HỢP (NCR)

#### Phần thân
Phần thân báo cáo hiển thị danh sách các tài liệu/dẫn chứng kèm theo. Các dòng được hiển thị dựa trên thứ tự của chứng từ được chọn.
- Hình ảnh theo phụ lục đính kèm (nếu có)
- Tài liệu/dẫn chứng kèm theo (nếu có):

Báo cáo hiển thị các mục nội dung sau:
- 1.1 Mô tả sự không phù hợp (KPH):
- 2.1 Đề xuất phương án xử lý nhằm khắc phục sự KPH:
- 2.2 Xử lý sự KPH: (Kết quả thực hiện)
- 2.3 Phân tích nguyên nhân gốc rễ gây ra sự KPH:
- 2.4 Đề nghị hành động phòng ngừa:
- 2.5 Kiểm tra thực hiện:
- 3. Xem xét hành động xử lý/phòng ngừa
- đóng phiếu NCR:
- Phòng Quản lý chất lượng

#### Phần cuối
Phần cuối của báo cáo bao gồm các thông tin xác nhận và ký duyệt:
- Giám đốc Dự án: (Ký và ghi rõ họ tên)
- Ngày
- Ký tên:
- Ngày

Báo cáo gồm 2 nhóm tiêu đề gộp chính để phân loại các mục nội dung.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 2) | - | `(evidence_attachment.name or '') + ((' (' + evidence_attachment.url + ')') if evidence_attachment.type == 'url' and evid` | Cho biết tên và đường dẫn URL của tài liệu đính kèm. | Kết hợp tên tài liệu (evidence_attachment.name) với đường dẫn URL nếu loại tài liệu là url. | Tên tài liệu đính kèm (evidence_attachment.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Báo cáo NCR

Báo cáo NCR được sử dụng để kiểm tra và đối soát các tài liệu liên quan đến dự án.

#### Xem báo cáo trên màn hình
Người dùng có thể xem báo cáo trực tiếp trên giao diện hệ thống để kiểm tra nhanh các thông tin cơ bản.

#### Xuất báo cáo
Hệ thống hỗ trợ xuất báo cáo dưới các định dạng sau:
*   In PDF: Định dạng chuẩn để lưu trữ và gửi cho các bên liên quan.
*   Xuất Excel: Định dạng cho phép tính toán và xử lý dữ liệu chi tiết.

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo NCR với các dòng dữ liệu giả định.

| (cột 2) |
|---|
| Tài liệu A (http://link.com) |
| Tài liệu B |
| Tài liệu C (http://link.com) |

Kiểm tra phép tính: Tài liệu A (http://link.com) + Tài liệu B = Tài liệu A (http://link.com) + Tài liệu B (chưa xác định [?])

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (cột 2) lấy từ đâu?
Kết hợp tên tài liệu (evidence_attachment.name) với đường dẫn URL nếu loại tài liệu là url. Nguồn: Tên tài liệu đính kèm. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
