---
title: Kiểm toán dự án
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_audit:project_audit_action_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Kiểm toán dự án

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.0.49, source đọc được 17.0.1.0.45; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.
> Phiên bản: hệ thống đang cài 17.0.1.0.17, source đọc được 17.0.1.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Kiểm toán dự án được sử dụng để tổng hợp kết quả đánh giá và kiểm soát chất lượng tại công trình. Báo cáo này dành cho bộ phận quản lý dự án và bộ phận kiểm soát chất lượng để theo dõi các lỗi phát sinh và yêu cầu khắc phục. Dữ liệu được trích xuất từ các chứng từ kiểm toán dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu project_audit_template.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Kiểm toán dự án được in từ chứng từ Kiểm toán dự án.

*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên các vòng lặp trong mẫu in.
*   Dòng con trong bảng Phạm vi đánh giá được lọc dựa trên điều kiện `quality_assessment == 'ncr'` từ các danh sách dòng tuân thủ và dòng tại công trường.
*   Dòng con trong bảng Yêu cầu khắc phục được lọc dựa trên điều kiện `quality_assessment == 'correction'` từ các danh sách dòng tuân thủ và dòng tại công trường.
*   Các dòng trong mẫu in được ẩn hoặc hiện dựa trên điều kiện `index == 0` để hiển thị nhãn Kiểm tra tuân thủ hệ thống quản lý chất lượng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp. Các nhóm tiêu đề gộp bao gồm:
- Phạm vi đánh giá (Số cột: 2)
- Phạm vi/vị trí (Số cột: 1)
- STT (Số cột: 1)
- Phạm vi/vị trí (Số cột: 1)
- STT (Số cột: 1)
- Sự không phù hợp (Số cột: 1)
- Diễn giải (nếu có) (Số cột: 1)
- STT (Số cột: 1)
- Yêu cầu khắc phục (Số cột: 1)
- Diễn giải (nếu có) (Số cột: 1)

Phần thân của báo cáo được cấu trúc qua các vòng lặp sinh dòng:
- Vòng lặp phạm vi đánh giá: Hiển thị các dòng thuộc nhóm kiểm tra tuân thủ hệ thống quản lý chất lượng.
- Vòng lặp chi tiết phạm vi: Hiển thị các dòng con thuộc phạm vi đánh giá.
- Vòng lặp sự không phù hợp: Hiển thị các dòng có trạng thái sự không phù hợp (ncr).
- Vòng lặp yêu cầu khắc phục: Hiển thị các dòng có trạng thái yêu cầu khắc phục (correction).

Thứ tự các dòng được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Phạm vi đánh giá | - | `'Kiểm tra tuân thủ hệ thống quản lý chất lượng' if index == 0 else ''` | Phạm vi đánh giá của báo cáo kiểm toán dự án. | Lấy giá trị từ trường Phạm vi đánh giá. | Phạm vi đánh giá (Phạm vi đánh giá) | [?] |
| Áp dụng | - | `'Phần ' + str(index + 1)` | [?] | [?] | [?] | [?] |
| Phạm vi/vị trí | - | `line.name or ''` | Phạm vi hoặc vị trí của đối tượng kiểm toán | Lấy giá trị từ trường Tên dòng | Phạm vi/vị trí (line.name) | [Code] |
| STT | - | `str(i + 1)` | [?] | [?] | [?] | [?] |
| Phạm vi/vị trí | - | `l or ''` | [?] | [?] | [?] | [?] |
| STT | - | `str(index + 1)` | Số thứ tự của các bản ghi trong báo cáo | Tính dựa trên vị trí của bản ghi trong danh sách | Số thứ tự (STT) | [Code] |
| Sự không phù hợp | - | `line.audit_error_name or ''` | [?] | [?] | [?] | [?] |
| Diễn giải (nếu có) | - | `format_multiline(data['_tools_']['html2plaintext'](line.description or ''))` | [?] | [?] | [?] | [?] |
| STT | - | `str(index + 1)` | Số thứ tự của các bản ghi trong báo cáo | Tính dựa trên vị trí của bản ghi trong danh sách | Số thứ tự (STT) | [Code] |
| Yêu cầu khắc phục | - | `line.audit_error_name or ''` | [?] | [?] | [?] | [?] |
| Diễn giải (nếu có) | - | `format_multiline(data['_tools_']['html2plaintext'](line.description or ''))` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo kiểm toán dự án được sử dụng để tổng hợp các phát hiện trong quá trình kiểm tra, đánh giá các điểm không phù hợp và yêu cầu khắc phục tại dự án.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo kiểm toán dự án.

| Phạm vi đánh giá | Áp dụng | Phạm vi/vị trí | STT | Phạm vi/vị trí | STT | Sự không phù hợp | Diễn giải (nếu có) | STT | Yêu cầu khắc phục | Diễn giải (nếu có) |
|---|---|---|---|---|---|---|---|---|---|---|
| Kiểm tra tuân thủ hệ thống quản lý chất lượng | Phần 1 | Kho bãi | 1 | Kho bãi | 1 | Thiếu hồ sơ | Cần bổ sung | 1 | Bổ sung ngay | Cần bổ sung |
| | | Thiết bị | 2 | Thiết bị | 2 | Lỗi vận hành | Cần sửa | 2 | Sửa lỗi | Cần sửa |

Phép tính:
1 + 1 = 2

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Phạm vi đánh giá lấy từ đâu?
Lấy giá trị từ trường Phạm vi đánh giá. Nguồn: Phạm vi đánh giá (Phạm vi đánh giá). Xem mục 7.

#### Cột Phạm vi/vị trí lấy từ đâu?
Lấy giá trị từ trường Tên dòng. Nguồn: Phạm vi/vị trí. Xem mục 7.

#### Cột STT lấy từ đâu?
Tính dựa trên vị trí của bản ghi trong danh sách. Nguồn: Số thứ tự (STT). Xem mục 7.

#### Cột STT lấy từ đâu?
Tính dựa trên vị trí của bản ghi trong danh sách. Nguồn: Số thứ tự (STT). Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Hệ thống không có bộ lọc riêng, báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
