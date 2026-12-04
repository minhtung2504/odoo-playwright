---
title: Phiếu Nhập Mua (PDF)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_phieu_nhap_mua_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Phiếu Nhập Mua (PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu Nhập Mua (PDF) được sử dụng để in chứng từ nhập hàng từ nhà cung cấp. Nhân viên kho hoặc kế toán sử dụng báo cáo này để đối chiếu hàng hóa thực tế với hóa đơn. Dữ liệu được lấy từ các dòng chi tiết của chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu mau_phieu_nhap_mua_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ chứng từ loại Bút toán.
Mỗi chứng từ được chọn sẽ sinh ra các dòng tương ứng với danh sách dòng của chứng từ đó.
Mẫu in không có điều kiện ẩn/hiện hoặc lọc dòng nào.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề PHIẾU NHẬP MUA, các hàng tiêu đề cột và các ô gộp thông tin như Họ tên người giao hàng, Đơn vị, Địa chỉ, Số hóa đơn, Ngày:, Tài khoản có, Diễn giải, KHO, Mã vật tư, VẬT TƯ, ĐVT, TK, SL, GIÁ, TIỀN, TỔNG CỘNG TIỀN HÀNG, CHI PHÍ, TỔNG CỘNG TIỀN THUẾ, TỔNG CỘNG, Ngày ..... tháng ..... năm ......, KẾ TOÁN TRƯỞNG, NGƯỜI LẬP BIỂU, (Ký, họ tên), (Ký, họ tên, đóng dấu).

Phần thân của báo cáo hiển thị các dòng dữ liệu từ danh sách dòng của chứng từ. Báo cáo hiển thị 8 cột dữ liệu. Thứ tự dòng hiển thị theo thứ tự chứng từ được chọn.

Phần cuối của báo cáo bao gồm các dòng tổng: TỔNG CỘNG TIỀN HÀNG, CHI PHÍ, TỔNG CỘNG TIỀN THUẾ, TỔNG CỘNG.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| KHO | - | `(line.purchase_order_id.picking_type_id.default_location_dest_id.complete_name) or ''` | [?] | [?] | [?] | [?] |
| Mã vật tư | - | `line.product_id.default_code or ''` | Mã vật tư là mã định danh của sản phẩm hoặc vật tư nhập kho. | Lấy từ trường Mã định danh mặc định của sản phẩm. | Mã vật tư (line.product_id.default_code) | [Code] |
| VẬT TƯ | - | `line.product_id.name or ''` | [?] | [?] | [?] | [?] |
| ĐVT | - | `line.product_uom_id.name or ''` | [?] | [?] | [?] | [?] |
| TK | - | `line.account_id.code or ''` | [?] | [?] | [?] | [?] |
| SL | - | `line.quantity or ''` | [?] | [?] | [?] | [?] |
| GIÁ | - | `line.price_unit or ''` | [?] | [?] | [?] | [?] |
| TIỀN | - | `line.price_subtotal or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Phiếu Nhập Mua (PDF)

Báo cáo Phiếu Nhập Mua (PDF) hiển thị thông tin chi tiết về các mặt hàng trong đơn nhập mua.

#### Cấu trúc báo cáo
Báo cáo bao gồm các cột sau:



#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo:

| KHO | Mã vật tư | VẬT TƯ | ĐVT | TK | SL | GIÁ | TIỀN |
|---|---|---|---|---|---|---|---|
| Kho A | VT001 | Vật tư 1 | Cái | 111 | 10 | 100 | 1000 |
| Kho A | VT002 | Vật tư 2 | Cái | 111 | 5 | 200 | 1000 |

Phép tính: 10 * 100 = 1000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Mã vật tư lấy từ đâu?
Lấy từ trường Mã định danh mặc định của sản phẩm. Nguồn: Mã vật tư. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
