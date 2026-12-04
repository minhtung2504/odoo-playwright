---
title: Kiểm toán dự án
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_audit:project_audit_action_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Kiểm toán dự án

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.0.49, source đọc được 17.0.1.0.45; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.
> Phiên bản: hệ thống đang cài 17.0.1.0.17, source đọc được 17.0.1.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Kiểm toán dự án được sử dụng để tổng hợp kết quả đánh giá và kiểm soát chất lượng tại công trường hoặc trong quá trình thi công. Báo cáo này phục vụ cho bộ phận quản lý dự án và bộ phận kiểm soát chất lượng để theo dõi các lỗi phát sinh và yêu cầu khắc phục. Dữ liệu được trích xuất từ các chứng từ kiểm toán dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu project_audit_template.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Kiểm toán dự án được trích xuất từ chứng từ Kiểm toán dự án.

*   Mẫu in được sinh ra từ chứng từ Kiểm toán dự án.
*   Dữ liệu được duyệt qua vòng lặp `scope_groups` để tạo các dòng cho bảng Table6.
*   Dữ liệu được duyệt qua vòng lặp `lines` của `scope_groups` để tạo các dòng cho bảng Table6.
*   Dữ liệu được lọc từ `compliance_line_ids` và `onsite_line_ids` với điều kiện `quality_assessment` là `ncr` để hiển thị tại bảng Table4.
*   Dữ liệu được lọc từ `compliance_line_ids` và `onsite_line_ids` với điều kiện `quality_assessment` là `correction` để hiển thị tại bảng CAR_TABLE.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Kiểm toán dự án được cấu trúc với các phần chính như sau:

Phần đầu
Phần này bao gồm các hàng tiêu đề và các ô gộp để định danh báo cáo. Các thông tin hiển thị bao gồm:
*   BÁO CÁO KIỂM TRA, ĐÁNH GIÁ CHẤT LƯỢNG DỰ ÁN
*   NỘI DUNG BÁO CÁO:
*   1- BIÊN BẢN KIỂM TRA, ĐÁNH GIÁ CHẤT LƯỢNG DỰ ÁN
*   2- BÁO CÁO HÌNH ẢNH
*   3- BÁO CÁO SỰ KHÔNG PHÙ HỢP – NCR (NẾU CÓ)
*   BIÊN BẢN KIỂM TRA, ĐÁNH GIÁ CHẤT LƯỢNG DỰ ÁN
*   I. Thành phần tham gia
*   2. Đại diện Ban chỉ huy công trường
*   II. Nội dung đánh giá
*   1. Công tác lấy mẫu
*   2. Kiểm tra tuân thủ hệ thống quản lý chất lượng
*   Mô tả:
*   Đề xuất:
*   3. Kiểm tra chất lượng thi công trên công trường
*   III. Kết quả đánh giá
*   3. Sự không phù hợp (NCR)
*   4. Yêu cầu khắc phục (CAR)
*   IV. Kiến nghị của Phòng QLCL

Phần thân
Phần thân của báo cáo hiển thị các dòng dữ liệu dựa trên các vòng lặp và điều kiện lọc sau:

1.  Kiểm tra tuân thủ hệ thống quản lý chất lượng: Hiển thị các dòng thuộc phạm vi đánh giá.
    *   Cột 1: Phạm vi đánh giá (hiển thị 'Kiểm tra tuân thủ hệ thống quản lý chất lượng' cho dòng đầu tiên).
    *   Cột 2: Áp dụng (hiển thị 'Phần' kèm số thứ tự).
    *   Cột 4: Phạm vi/vị trí (hiển thị tên phạm vi).
    *   Cột 3: STT (hiển thị số thứ tự).
    *   Cột 4: Phạm vi/vị trí (hiển thị nội dung dòng).

2.  Sự không phù hợp (NCR): Hiển thị các dòng có trạng thái đánh giá là 'ncr'.
    *   Cột 1: STT
    *   Cột 2: Sự không phù hợp
    *   Cột 3: Diễn giải (nếu có)

3.  Yêu cầu khắc phục (CAR): Hiển thị các dòng có trạng thái đánh giá là 'correction'.
    *   Cột 1: STT
    *   Cột 2: Yêu cầu khắc phục
    *   Cột 3: Diễn giải (nếu có)

Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối
Phần cuối của báo cáo bao gồm các thông tin về ngày tháng và các mục kiến nghị:
*   IV. Kiến nghị của Phòng QLCL
*   …, ngày … tháng … năm 20…
*   Các thông tin bổ sung tại các dòng cuối bao gồm: Kết luận, Kiến nghị chung, và các thông tin về Đơn vị kiểm toán, Người kiểm tra, Người quản lý, Đại diện Ban chỉ huy, Người thực hiện, Người kiểm tra, Người quản lý, Người thực hiện.

> **Lưu ý:** Các dòng dữ liệu trong phần thân được hiển thị dựa trên việc lọc các dòng có trạng thái đánh giá tương ứng với từng loại báo cáo (NCR hoặc CAR).

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Phạm vi đánh giá | - | `'Kiểm tra tuân thủ hệ thống quản lý chất lượng' if index == 0 else ''` | Phạm vi đánh giá của báo cáo kiểm toán dự án. | Lấy giá trị từ trường Phạm vi đánh giá. | Phạm vi đánh giá (Phạm vi đánh giá) | [?] |
| Áp dụng | - | `'Phần ' + str(index + 1)` | [?] | [?] | [?] | [?] |
| Phạm vi/vị trí | - | `line.name or ''` | Phạm vi hoặc vị trí của đối tượng kiểm toán | Lấy giá trị từ trường Tên dòng | Phạm vi hoặc vị trí của đối tượng kiểm toán (Tên dòng) | [Code] |
| STT | - | `str(i + 1)` | Số thứ tự của các bản ghi trong báo cáo | Tính dựa trên vị trí của bản ghi trong danh sách | Số thứ tự (STT) | [Code] |
| Phạm vi/vị trí | - | `l or ''` | Phạm vi hoặc vị trí của đối tượng kiểm toán | Lấy giá trị từ trường Phạm vi/vị trí (nhan) | Phạm vi/vị trí (nhan) | [Code] |
| STT | - | `str(index + 1)` | Số thứ tự của các bản ghi trong báo cáo | Tính dựa trên vị trí của bản ghi trong danh sách | Số thứ tự (STT) | [Code] |
| Sự không phù hợp | - | `line.audit_error_name or ''` | [?] | [?] | [?] | [?] |
| Diễn giải (nếu có) | - | `format_multiline(data['_tools_']['html2plaintext'](line.description or ''))` | [?] | [?] | [?] | [?] |
| STT | - | `str(index + 1)` | Số thứ tự của các bản ghi trong báo cáo | Tính dựa trên vị trí của bản ghi trong danh sách | Số thứ tự (STT) | [Code] |
| Yêu cầu khắc phục | - | `line.audit_error_name or ''` | [?] | [?] | [?] | [?] |
| Diễn giải (nếu có) | - | `format_multiline(data['_tools_']['html2plaintext'](line.description or ''))` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo kiểm toán dự án được sử dụng để tổng hợp các kết quả kiểm tra, xác định các điểm không phù hợp và yêu cầu khắc phục trong quá trình kiểm toán dự án.

#### Bảng cột



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo kiểm toán dự án.

| Phạm vi đánh giá | Áp dụng | Phạm vi/vị trí | STT | Phạm vi/vị trí | STT | Sự không phù hợp | Diễn giải (nếu có) | STT | Yêu cầu khắc phục | Diễn giải (nếu có) |
|---|---|---|---|---|---|---|---|---|---|---|
| Kiểm tra tuân thủ hệ thống quản lý chất lượng | Phần 1 | Thiết bị A | 1 | Thiết bị A | 1 | Lỗi kỹ thuật | Mô tả lỗi | 1 | Thay thế | Mô tả thay thế |
| | Phần 2 | Thiết bị B | 2 | Thiết bị B | 2 | Thiếu hồ sơ | Thiếu giấy tờ | 2 | Bổ sung | Mô tả bổ sung |

Kiểm tra phép tính:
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
Lấy giá trị từ trường Tên dòng. Nguồn: Phạm vi hoặc vị trí của đối tượng kiểm toán (Tên dòng). Xem mục 7.

#### Cột STT lấy từ đâu?
Tính dựa trên vị trí của bản ghi trong danh sách. Nguồn: Số thứ tự (STT). Xem mục 7.

#### Cột Phạm vi/vị trí lấy từ đâu?
Lấy giá trị từ trường Phạm vi/vị trí (nhan). Nguồn: Phạm vi/vị trí (nhan). Xem mục 7.

#### Cột STT lấy từ đâu?
Tính dựa trên vị trí của bản ghi trong danh sách. Nguồn: Số thứ tự (STT). Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Hệ thống không có bộ lọc và báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
