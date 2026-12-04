---
title: Thẻ tài sản cố định (S23-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S23-DN
report_id: l10n_vn_xb_account_asset:account_asset_card
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Thẻ tài sản cố định (S23-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Thẻ tài sản cố định (S23-DN) được sử dụng để cung cấp thông tin chi tiết về từng tài sản cố định cho bộ phận kế toán và quản lý tài sản. Báo cáo này giúp theo dõi thông tin định danh, tình trạng và các thông số kỹ thuật của tài sản. Dữ liệu được trích xuất từ các chứng từ tài sản cố định trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mẫu in Thẻ tài sản cố định (S23-DN) được thiết lập với các đặc điểm sau:

*   Dữ liệu được trích xuất từ mẫu Tài sản cố định.
*   Hệ thống duyệt qua danh sách các tài sản được chọn để tạo dòng cho báo cáo.
*   Báo cáo hiển thị tên tài sản kèm theo tên của mẫu in.
*   Mẫu in này không có bộ lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm phần đầu với các hàng tiêu đề cột và ô gộp, phần thân hiển thị danh sách các chứng từ và phần cuối.

Phần đầu
Bao gồm các hàng tiêu đề cột và các ô gộp để phân loại thông tin.

Phần thân
Hệ thống lặp qua danh sách các chứng từ được chọn để hiển thị thông tin chi tiết. Thứ tự hiển thị dựa trên thứ tự của các chứng từ được chọn.

Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này được sử dụng để in thẻ tài sản cố định theo mẫu S23-DN.

#### Xem trực tiếp trên màn hình
Hệ thống hiển thị thông tin tài sản dựa trên dữ liệu của tài sản được chọn.

#### In PDF
Báo cáo hiển thị thông tin tài sản theo mẫu S23-DN.

#### Xuất Excel
Báo cáo hiển thị thông tin tài sản theo mẫu S23-DN.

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
#### Vì sao báo cáo không có dòng tổng?
Báo cáo này được sử dụng để in thẻ tài sản cố định theo mẫu S23-DN nên không có dòng tổng riêng.

#### Vì sao báo cáo chỉ hiển thị thông tin của một tài sản?
Hệ thống hiển thị thông tin tài sản dựa trên dữ liệu của tài l sản được chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
