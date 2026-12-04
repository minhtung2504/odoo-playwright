---
title: Construction Value Sheet
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_ipc_report:construction_value_sheet_action_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Construction Value Sheet

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng tính toán giá trị xây lắp hoàn thành được sử dụng để tổng hợp và quản lý giá trị thi công của các hạng mục công việc trong dự án. Báo cáo này dành cho bộ phận quản lý dự án và bộ phận kinh tế để theo dõi tiến độ thanh toán và khối lượng hoàn thành. Dữ liệu được trích xuất từ các chứng từ nghiệm thu và thanh toán trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu construction_value_sheet_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ thuộc loại Chứng từ thanh toán giữa các đơn vị thi công.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên danh sách các dòng trong bảng khối lượng công việc (`boq_line_ids`).
*   Hệ thống lọc và hiển thị các dòng dựa trên loại hiển thị của dòng (`display_type`), trong đó các dòng không thuộc loại `line_note` và `line_section` sẽ được hiển thị.
*   Các dòng con được lọc dựa trên điều kiện `line.display_type` để xác định nội dung hiển thị trên báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các thông tin hiển thị tại phần đầu bao gồm:
- BIỂU MẪU: CC1-KSCPHĐ-02-F5
- BẢNG TÍNH TOÁN GIÁ TRỊ XÂY LẮP HOÀN THÀNH
- Căn cứ Phụ lục Hợp đồng số:………………………….Ngày…..tháng…...năm……
- Các hàng tiêu đề cột bao gồm: STT, HẠNG MỤC CÔNG VIỆC, TÊN CÔNG VIỆC, ĐVT, THEO HỢP ĐỒNG, KHỐI LƯỢNG THANH TOÁN, GIÁ TRỊ THANH TOÁN, ĐÁNHGIÁ %, KHỐILƯỢNG, ĐƠNGIÁ, THÀNHTIỀN, KỲTRƯỚC, KỲNÀY, CỘNGDỒN, (1), (2), (3), (4), (5), (6)=(4)*(5), (7), (8), (9)=(7)+(8), (10)=(5)*(7), (11)=(5)*(8), (12)=(10)+(11), (13)=(12)/(6), #VALUE!, #VALUE!, #VALUE!, #VALUE!, #VALUE!, #VALUE!, Tổng cộng, #VALUE!, Thuế VAT, Tổng cộng sau VAT, #VALUE!, ……, ngày …. tháng ….năm …., ……, ngày …. tháng ….năm …., ……, ngày …. tháng ….năm …., [Trưởng P.KSCPHĐ ký chính thứcChuyên viên Tổ kinh tế P.KSCPHĐ ký nháy], [GĐ BĐHDA ký chính thứcVà đóng dấu (nếu BĐHDA có dấu riêng)], [Ký chính thức và đóng dấu]

#### Phần thân
Phần thân của báo cáo được cấu trúc dựa trên danh mục công việc. Hệ thống duyệt qua danh mục công việc và hiển thị các dòng dựa trên loại hiển thị:
- Dòng phân đoạn: Hiển thị khi loại hiển thị là `line_section`.
- Dòng ghi chú: Hiển thị khi loại hiển thị là `line_note`.
- Dòng dữ liệu: Hiển thị khi loại hiển thị không thuộc `line_note` và `line_section`.

Thứ tự các dòng được sắp xếp theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT / (1) | - | `line.level or ''` | [?] | [?] | [?] | [?] |
| HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) | - | `line.description or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [?]

### Ví dụ
Ví dụ số liệu minh họa cho báo cáo Construction Value Sheet.

| STT / (1) | HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) |
|---|---|
| 1 | Đào móng |
| 2 | Xây tường |
| 3 | Lát gạch |

Phép tính: 1 + 1 = 2 (số liệu minh họa)

Lưu ý:
Các thông tin về ý nghĩa, cách tính và nguồn của các cột STT / (1) và HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) chưa xác định [?].

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
