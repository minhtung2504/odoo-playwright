# Mua hàng: RFQ đến xác nhận

<!-- Ví dụ chuỗi case: XN-01 dùng tiếp đơn mua RFQ-01 tạo ra ("phụ thuộc").
     Giả định chưa xác nhận trên màn hình ghi ở mục "Giả định" (mã M1, M2... theo tài liệu quy trình). -->

- bộ test: ai_mua_hang
- model: purchase.order
- menu: purchase
- nghiệp vụ: Phòng mua hàng lập yêu cầu báo giá gửi nhà cung cấp vật tư rồi xác nhận đơn.
- ghi chú: Không tạo master data: lấy nhà cung cấp và sản phẩm có thật bằng resolve_purchase_master_data() (ghim bằng ODOO_TEST_VENDOR/ODOO_TEST_PRODUCT).

## RFQ-03: Bắt buộc chọn nhà cung cấp

- trạng thái: duyệt
- hàm: test_rfq_03_khong_luu_duoc_rfq_thieu_ncc
- mô tả: Không lưu được yêu cầu báo giá khi chưa chọn nhà cung cấp.
- loại: âm

### Dữ liệu

- invalid_field: partner_id

### Các bước

1. Mở ứng dụng Mua hàng | Từ màn hình chính chọn Purchase; danh sách mặc định là RFQ.
2. Lưu khi chưa chọn nhà cung cấp | Bấm New rồi lưu ngay.

### Kết quả mong đợi

- Ô partner_id được đánh dấu không hợp lệ và RFQ không được lưu.

## RFQ-01: Lập yêu cầu báo giá một dòng

- trạng thái: duyệt
- hàm: test_rfq_01_lap_rfq_mot_dong
- mô tả: Lập RFQ một dòng 100 x 90.000 đ cho nhà cung cấp có thật; thuế lấy mặc định từ sản phẩm.
- tiền điều kiện: Nhà cung cấp và sản phẩm lấy bằng resolve_purchase_master_data().
- loại: dương

### Dữ liệu

- qty: 100
- price_unit: 90000
- state_after_save: draft

### Các bước

1. Mở ứng dụng Mua hàng | Từ màn hình chính chọn Purchase.
2. Tạo yêu cầu báo giá | Bấm New, chọn đúng nhà cung cấp.
3. Thêm sản phẩm vào RFQ | Add a product, nhập Quantity và Unit Price.
4. Lưu RFQ | Bấm lưu; RFQ ở trạng thái RFQ.

### Kết quả mong đợi

- purchase.order ở state draft, đúng nhà cung cấp, một dòng 100 x 90.000.
- Tiền hàng 9.000.000 đ; tiền thuế và tổng tính theo thuế mua của sản phẩm.

## XN-01: Xác nhận đơn mua

- trạng thái: duyệt
- hàm: test_xn_01_xac_nhan_don
- phụ thuộc: RFQ-01
- mô tả: Bấm Confirm Order trên RFQ vừa lập.
- loại: dương

### Dữ liệu

- state_after_confirm: ["to approve", "purchase", "done"]

### Các bước

1. Xác nhận đơn mua | Mở RFQ vừa lưu, bấm Confirm Order; đồng ý nếu Odoo hỏi về ngày.

### Kết quả mong đợi

- Đơn chuyển sang một trong các trạng thái state_after_confirm.

### Giả định

- M2: Confirm Order đi tới To Approve hoặc thẳng Purchase Order tùy cấu hình duyệt.
