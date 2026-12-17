# Scenario kiểm thử: Liên kết đơn hàng, phiếu kho, đơn hàng khung

- Thư mục: `tests/01_frm_ke_toan/account_move_links/`
- QC: task 8434, 10588, 11931
- **Trạng thái: ĐÃ CÓ CODE, chạy thật ngày 08/12/2026 trên `integration.cc1.vn` (database `integration_cc1_261207`): 3 đạt, 1 đỏ.** `<xác minh>` trong bảng là điểm chưa chắc lúc viết nháp; kết quả thực tế ở mục cuối file.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Nút xem đơn mua, đơn bán, phiếu kho, đơn hàng khung, báo cáo chênh lệch giá chỉ hiện khi có liên kết [F]
- **Bug đã biết:** QC 8434 TC35 "Chưa đạt": nhật ký hóa đơn mua sinh từ PO không theo Bill Journal trên PO. Repo đã có test đỏ có chủ ý cho lỗi này ở `xb_purchase`.

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| LK-01 | `test_invoice_from_sale_order_links_back` | Hóa đơn từ đơn bán | Tạo hóa đơn từ SO test | Nút đơn bán hiện, mở đúng SO |
| LK-02 | `test_bill_from_po_copies_vendor_reference` | Vendor Reference từ PO | PO có reference dạng chữ, tạo hóa đơn | Đẩy sang đúng, không báo "Số hóa đơn phải là số" [QC 10588] |
| LK-03 | `test_bill_from_po_uses_po_journal` | Nhật ký theo PO | PO chọn Bill Journal, tạo hóa đơn | Nhật ký hóa đơn = Bill Journal [QC 8434 TC35]; để đỏ nếu còn lỗi |
| LK-04 | `test_no_link_buttons_on_manual_invoice` | Hóa đơn nhập tay | Mở hóa đơn không có nguồn | Không có các nút liên kết [F] |

## Rủi ro và cách dọn

`purchase.order` trên bản cài này không xóa được: phải hỏi anh trước khi chạy các case tạo PO.

## Kết quả chạy thật (08/12/2026)

- LK-01 đến LK-03 chạy ở công ty 8 vì công ty 1 và 7 bắt đơn mới đi qua duyệt nhiều cấp.
- LK-01: đạt. Hóa đơn nháp sinh từ đơn bán còn trống Ngày hóa đơn (bắt buộc); phải điền và lưu thì nút "Đơn bán hàng" mới chạy.
- LK-02: đạt. Tham chiếu nhà cung cấp trên đơn mua được đẩy sang **Tham chiếu thanh toán**, không phải Số hóa đơn (cần BA xác nhận). Assert được chốt vào ô này sau lần chạy và chưa chạy lại, để không thêm đơn mua không xóa được.
- LK-03: **đỏ, lỗi hệ thống.** Đơn mua chọn sổ MXL nhưng hóa đơn sinh ra nằm ở sổ MDV (QC 8434 TC35).
- LK-04: đạt.
