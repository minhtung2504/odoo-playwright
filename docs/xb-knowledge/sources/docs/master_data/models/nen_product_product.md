---
title: Biến thể Sản phẩm
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: product.product
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Biến thể Sản phẩm

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Biến thể Sản phẩm dùng để quản lý các thuộc tính khác nhau của sản phẩm.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng cấu hình thẻ, in nhãn, tạo mã mặc định và quản lý kho, phân tích báo cáo, liên kết sản xuất mua hàng và yêu cầu sửa chữa.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Configure tags, Xem cây tồn kho, Xem doanh số, Xem đơn mua hàng, Xem đơn sản xuất, Xem định mức nguyên liệu, Xem sản phẩm được sử dụng trong định mức nào.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Inventory, Expenses

## Hỏi đáp nhanh

#### Biến thể Sản phẩm: Làm thế nào để thiết lập thẻ cho sản phẩm?
Cách hỏi khác: Cách gắn thẻ cho sản phẩm; Cách cấu hình thẻ?
Sử dụng nút Configure tags để thiết lập thẻ cho sản phẩm. Xem mục 4 trong phần Xem thông tin và cấu hình biến thể sản phẩm.

#### Biến thể Sản phẩm: Làm thế nào để xem doanh số của sản phẩm?
Cách hỏi khác: Xem doanh số ở đâu?; Cách xem dữ liệu doanh số?
Sử dụng nút Xem doanh số để xem dữ liệu doanh số. Điều kiện áp dụng cho người dùng có quyền xem tài liệu cá nhân. Xem mục 2 trong phần Xem các báo cáo và dữ liệu liên quan.

#### Biến thể Sản phẩm: Làm thế nào để xem các lô sản xuất?
Cách hỏi khác: Xem lô sản xuất ở đâu?; Cách xem lô sản xuất?
Sử dụng nút Mở lô sản xuất để xem các lô sản xuất. Điều kiện yêu cầu quyền production lot. Xem mục 4 trong phần Kiểm tra các thông tin bổ sung tùy theo quyền hạn và điều kiện hệ thống.

#### Biến thể Sản phẩm: Làm thế nào để xem quy tắc cất giữ liên quan?
Cách hỏi khác: Xem quy tắc cất giữ ở đâu?; Cách xem quy tắc cất giữ?
Sử dụng nút Xem quy tắc cất giữ liên quan để xem các quy tắc cất giữ liên quan đến sản phẩm. Điều kiện yêu cầu quyền stock multi locations. Xem mục 5 trong phần Kiểm tra các thông tin bổ sung tùy theo quyền hạn và điều kiện hệ thống.

#### Biến thể Sản phẩm: Làm thế nào để xem dung lượng lưu trữ?
Cách hỏi khác: Xem Storage Capacities ở đâu?; Cách xem dung lượng lưu trữ?
Sử dụng nút Storage Capacities để xem thông tin về dung lượng lưu trữ. Điều kiện yêu cầu quyền stock storage categories. Xem mục 7 trong phần Kiểm tra các thông tin bổ sung tùy theo quyền hạn và điều kiện hệ thống.

#### Biến thể Sản phẩm: Mã mặc định của sản phẩm được lấy từ đâu?
Cách hỏi khác: Cách tạo mã mặc định; Hệ thống tự tạo mã ở đâu
Hệ thống tự động tạo mã mặc định cho sản phẩm.
Xem mục 1. Cấu hình và Nhãn.

#### Biến thể Sản phẩm: Ai có quyền cập nhật số lượng hiện có?
Cách hỏi khác: Quyền cập nhật số lượng; Ai được sửa số lượng?
Yêu cầu quyền Administrator.
Xem mục 2. Quản lý Kho và Cung ứng.

#### Biến thể Sản phẩm: Xem báo cáo doanh số lấy dữ liệu từ đâu?
Cách hỏi khác: Nguồn dữ liệu báo cáo doanh số; Xem doanh số ở đâu
Dữ liệu doanh số yêu cầu quyền sở hữu tài liệu.
Xem mục 3. Phân tích và Báo cáo.

#### Biến thể Sản phẩm: Xem quy tắc cất giữ liên quan cần quyền gì?
Cách hỏi khác: Quyền xem quy tắc cất giữ; Ai được xem quy tắc cất giữ?
Yêu cầu quyền stock multi locations.
Xem mục 6. Kiểm tra các thông tin bổ sung tùy theo quyền hạn và điều kiện hệ thống.

#### Biến thể Sản phẩm: Biến Sản phẩm: Xem dung lượng lưu trữ cần quyền gì?
Cách hỏi khác: Quyền xem Storage Capacities; Ai được xem dung lượng lưu trữ?
Yêu cầu quyền stock storage categories.
Xem mục 6. Kiểm tra các thông tin bổ sung tùy theo quyền hạn và điều kiện hệ thống.

#### Biến thể Sản phẩm: Xem các lô sản xuất cần quyền gì?
Cách hỏi khác: Quyền mở lô sản xuất; Ai được xem lô sản xuất?
Yêu cầu quyền production lot.
Xem mục 6. Kiểm tra các thông tin bổ sung tùy theo quyền hạn và điều kiện hệ thống.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập menu Inventory ‣ Reporting ‣ Stock hoặc Expenses ‣ Configuration ‣ Expense Products để quản lý Biến thể Sản phẩm.

Danh mục cần khai báo trước:
- Mẫu sản phẩm
- Tiền tệ định giá

Cách cấp số chứng từ: không có.

## Quy trình

Biến thể Sản phẩm không có trường trạng thái.

### Các bước chính của chức năng

Người dùng có thể thực hiện các thao tác sau trên Biến thể Sản phẩm:

1. Cấu hình và Nhãn:
   - Cấu hình thẻ: Thực hiện cấu hình các thẻ liên quan.
   - In nhãn: Thực hiện in nhãn cho sản phẩm.
   - Tạo mã mặc định: Hệ thống tự động tạo mã mặc định cho sản phẩm.

2. Quản lý Kho và Cung ứng:
   - Bổ sung: Thực hiện bổ sung hàng hóa.
   - Quy tắc cất giữ: Xem các quy tắc cất giữ hàng hóa.
   - Dung lượng lưu trữ: Xem thông tin về dung lượng lưu trữ.
   - Địa điểm: Xem danh sách địa điểm khi số lượng hiện có bằng 0.
   - Dự báo: Xem thông tin dự báo khi Nhập hàng và Xuất hàng đều bằng 0.
   - Cập nhật số lượng: Cập nhật số lượng hàng hiện có (yêu cầu quyền Administrator).
   - Xem các dòng di chuyển kho: Xem chi tiết các dòng di chuyển kho.
   - Xem điểm đặt hàng: Xem các điểm đặt hàng.
   - Mở lô sản phẩm: Xem các lô sản phẩm.
   - Xem các quy tắc cất giữ liên quan: Xem các quy tắc cất giữ liên quan đến sản phẩm.

3. Phân tích và Báo cáo:
   - Lịch sử: Xem lịch sử biến động của sản phẩm.
   - Báo cáo tồn kho: Xem báo cáo tồn kho.
   - Báo cáo dự báo: Xem báo cáo dự báo.
   - Xem báo cáo định giá tồn kho: Xem báo cáo định giá tùy theo phương pháp tính chi phí (FIFO hoặc Average).
   - Xem doanh số: Xem dữ liệu doanh số (yêu cầu quyền sở hữu tài liệu).

4. Liên kết Sản xuất và Mua hàng:
   - Xem định mức nguyên liệu: Xem các định mức nguyên liệu liên quan.
   - Xem sản phẩm được sử dụng trong định mức: Xem các sản phẩm được sử dụng trong định mức.
   - Xem đơn mua hàng: Xem các đơn mua hàng liên quan.
   - Xem đơn hàng sản xuất: Xem các đơn hàng sản xuất.

5. Yêu cầu sửa chữa:
   - Yêu cầu sửa chữa: Xem hoặc tạo yêu cầu sửa chữa cho sản phẩm.

> **Lưu ý:** Các nút như Cập nhật số lượng hiện có và Xem báo cáo dự báo không hiển thị trên giao diện.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xem thông tin và cấu hình biến thể sản phẩm
1. Truy cập menu Product Variants.
2. Chọn biến thể sản phẩm cần xem.
3. Xem các thông tin liên quan như Repair Request, the product template., Replenishment, Forecast, History và Generate default code.
4. Sử dụng nút Configure tags để thiết lập thẻ cho sản phẩm.
5. Xem các báo cáo và dữ liệu liên quan qua các nút:
    - Xem cây tồn kho để xem cây tồn kho.
    - Xem doanh số để xem doanh số (áp dụng cho người dùng có quyền xem tài liệu cá nhân).
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem định mức nguyên liệu để xem định mức nguyên liệu.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
6. Kiểm tra các thông tin bổ sung tùy theo quyền hạn và điều kiện hệ thống:
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức nào để xem sản phẩm được sử dụng trong định mức nào.
    - Xem các dòng di chuyển kho để xem các dòng di chuyển kho.
    - Xem điểm đặt hàng để xem điểm đặt hàng.
    - Mở lô sản xuất để mở lô sản xuất (yêu cầu quyền production lot).
    - Xem quy tắc cất giữ liên quan để xem quy tắc cất giữ liên quan (yêu cầu quyền stock multi locations).
    - Storage Capacities để xem dung lượng lưu trữ (yêu cầu quyền stock storage categories).
    - Xem định mức để xem định mức.
    - Xem doanh số để xem doanh số.
    - Xem đơn mua hàng để xem đơn mua hàng.
    - Xem đơn sản xuất để xem đơn sản xuất.
    - Xem sản phẩm được sử dụng trong định mức

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản cập nhật giá chuẩn sản phẩm
Kịch bản này mô tả việc thay đổi giá chuẩn của một Biến thể Sản phẩm khi phương thức tính giá không phải là FIFO.

1. Người dùng thay đổi giá chuẩn của Biến thể Sản phẩm.
2. Hệ thống kiểm tra nếu loại sản phẩm thay đổi và không phải là Dịch vụ, hệ thống đặt Trạng thái theo dõi dịch vụ thành Không và xóa liên kết Dự án.
3. Hệ thống kiểm tra nếu giá chuẩn thay đổi và phương thức tính giá không phải là FIFO, hệ thống cập nhật giá chuẩn.
4. Hệ thống cập nhật dữ liệu vào Lớp giá trị tồn kho.
5. Hệ thống tạo Bút toán dựa trên cấu hình của trường Tài khoản nợ và Tài khoản có.

Số liệu minh họa:
- Giá chuẩn cũ: 100
- Giá chuẩn mới: 120
- Phương thức tính giá: Average
- Tài khoản nợ: [Giá trị từ trường Tài khoản nợ]
- Tài khoản có: [Giá trị từ trường Tài khoản có]

Kết quả:
- Hệ thống cập nhật giá chuẩn mới.
- Hệ thống cập nhật Lớp giá trị tồn kho.
- Hệ thống tạo Bút toán với các dòng Nợ/Có tương ứng với cấu hình tài khoản.

### Kịch bản tạo mã mặc định cho sản phẩm
Kịch bản này mô tả quá trình hệ thống tự động cấp mã cho sản phẩm khi người dùng thực hiện thao tác tạo mã mặc định.

1. Người dùng nhấn nút Tạo mã mặc định trên Biến thể Sản phẩm.
2. Hệ thống kiểm tra cấu hình Danh mục sản phẩm xem có cho phép tạo mã mặc định hay không.
3. Nếu Danh mục sản phẩm được cấu hình, hệ thống lấy mã mặc định tiếp theo từ Danh mục sản phẩm.
4. Hệ thống cập nhật Mã mặc định của Sản phẩm với giá trị vừa lấy được.

Số liệu minh họa:
- Danh mục sản phẩm: Cho phép tạo mã mặc định.
- Mã mặc định hiện tại: [?]
- Mã mặc định tiếp theo trong Danh mục: ABC-001

Kết quả:
- Trường Mã mặc định của Sản phẩm thay đổi giá trị thành ABC-001.
- Hệ thống không sinh chứng từ.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (47 trường); 37 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Giá bán | Sales Price | The sale price is managed from the product template. Click on the 'Configure Variants' button to set the extra attribute prices. | Chuẩn Odoo |
| Mã tham chiếu nội bộ | Internal Reference | - | Chuẩn Odoo |
| Đang hoạt động | Active | If unchecked, it will allow you to hide the product without removing it. | Chuẩn Odoo |
| Mẫu sản phẩm | Product Template | - | Chuẩn Odoo |
| Mã vạch | Barcode | International Article Number used for product identification. | Chuẩn Odoo |
| Giá trị thuộc tính | Attribute Values | - | Chuẩn Odoo |
| Giá trị biến thể | Variant Values | - | Chuẩn Odoo |
| Chi phí | Cost | Value of the product (automatically computed in AVCO).         Used to value the product when the purchase cost is not known (e.g. inventory adjustment).         Used to compute margins on sale orders. | Chuẩn Odoo |
| Thể tích | Volume | - | Chuẩn bị ghi đè |
| Khối lượng | Weight | - | Chuẩn Odoo |
| Kiện sản phẩm | Product Packages | Gives the different ways to package the same product. | Chuẩn Odoo |
| Thẻ sản phẩm bổ sung | Additional Product Tags | - | Chuẩn Odoo |
| Hình ảnh | Image | - | Chuẩn Odoo |
| Số lượng hiện có | Quantity On Hand | Current quantity of products. In a context with a single Stock Location, this includes goods stored at this Location, or any of its children. In a context with a single Warehouse, this includes goods stored in the Stock Location of this Warehouse, or any of its children. stored in the Stock Location of the Warehouse of this Shop, or any of its children. Otherwise, this includes goods stored in any Stock Location with 'internal' type. | Chuẩn Odoo |
| Số lượng dự báo | Forecasted Quantity | Forecast quantity (computed as Quantity On Hand - Outgoing + Incoming) In a context with a single Stock Location, this includes goods stored in this location, or any of its children. In a context with a single Warehouse, this includes goods stored in the Stock Location of this Warehouse, or any of its children. Otherwise, this includes goods stored in any Stock Location with 'internal' type. | Chuẩn Odoo |
| Số lượng có thể sử dụng | Free To Use Quantity | Forecast quantity (computed as Quantity On Hand - reserved quantity) In a context with a single Stock Location, this includes goods stored in this location, or any of its children. In a context with a single Warehouse, this includes goods stored in the Stock Location of this Warehouse, or any of its children. Otherwise, this includes goods stored in any Stock Location with 'internal' type. | Chuẩn Odoo |
| Nhập hàng | Incoming | Quantity of planned incoming products. In a context with a single Stock Location, this includes goods arriving to this Location, or any of its children. In a context with a single Warehouse, this includes goods arriving to the Stock Location of this Warehouse, or any of its children. Otherwise, this includes goods arriving to any Stock Location with 'internal' type. | Chuẩn Odoo |
| Xuất hàng | Outgoing | Quantity of planned outgoing products. In a context with a single Stock Location, this includes goods leaving this Location, or any of its children. In a context with a single Warehouse, this includes goods leaving the Stock Location of this Warehouse, or any of its children. Otherwise, this includes goods leaving any Stock Location with 'internal' type. | Chuẩn Odoo |
| Số lượng dịch chuyển nhập kho | Nbr Moves In | Number of incoming stock moves in the past 12 months | Chuẩn Odoo |
| Số lượng dịch chuyển xuất kho | Nbr Moves Out | Number of outgoing stock moves in the past 12 months | Chuẩn Odoo |
| Quy tắc tái đặt hàng | Reordering Rules | - | Chuẩn Odoo |
| Số lượng tái đặt hàng tối thiểu | Reordering Min Qty | - | Chuẩn Odoo |
| Số lượng tái đặt hàng tối đa | Reordering Max Qty | - | Chuẩn Odoo |
| Hiện nút trạng thái SL hiện có | Show On Hand Qty Status Button | - | Chuẩn Odoo |
| Hiển thị nút trạng thái SL dự báo | Show Forecasted Qty Status Button | - | Chuẩn Odoo |
| Cảnh báo cập nhật giá tiêu chuẩn | Standard Price Update Warning | - | Chuẩn Odoo |
| # Danh mục vật tư | # Bill of Material | - | Chuẩn Odoo |
| # BoM được sử dụng | # BoM Where Used | - | Chuẩn Odoo |
| Đã sản xuất | Manufactured | - | Chuẩn Odoo |
| Đã mua | Purchased | - | Chuẩn Odoo |
| Chi phí trung bình | Average Cost | - | Chuẩn Odoo |
| Tổng giá trị | Total Value | - | Chuẩn Odoo |
| Tiền tệ định giá | Valuation Currency | Technical field to correctly show the currently selected company's currency that corresponds to the totaled value of the product's valuation layers | Chuẩn Odoo |
| Phương pháp tính chi phí | Cost Method | - | Chuẩn Odoo |
| Dài | Length | The length of the product in millimeter | Tùy chỉnh Xboss |
| Rộng | Width | The width of the product in millimeter | Tùy chỉnh Xboss |
| Cao | Height | The height of the product in millimeter | Tùy chỉnh Xboss |
| SF | SF | Stowage Factor, the factor that will be used in stowage volume calculation. I.e. Stowage Vol. = L * W * H * SF | Tùy chỉnh Xboss |
| Thể tích chất xếp | Stowage Volume | The stowage volume of the product in cubic meters | Tùy chỉnh Xboss |
| Đã bán | Sold | - | Chuẩn Odoo |
| Brand | Brand | Nhãn hiệu của sản phẩm. | Tùy chỉnh Xboss |
| Color | Color | Màu sắc tùy chỉnh. | Tùy chỉnh Xboss |
| Model | Model | Kiểu dáng mẫu. | Tùy chỉnh Xboss |
| Year | Year | Năm sản xuất. | Tùy chỉnh Xboss |
| Is Machine | Is Machine | Xác định sản phẩm là máy móc. | Tùy chỉnh Xboss |
| Machine Repair Request | Machine Repair Request | - | Tùy chỉnh Xboss |
| BOQ Type | BOQ Type | Loại báo giá khối lượng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Giá bán | Tự tính | tự tính từ List price, Giá bổ sung cho biến thể, Uom | - | Khóa khi theo điều kiện trên màn hình |
| Mã tham chiếu nội bộ | Người dùng nhập | gán thêm khi lưu mới | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Mẫu sản phẩm | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Mã vạch | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Giá trị thuộc tính | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Giá trị biến thể | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Chi phí | Người dùng nhập | - | - | Luôn sửa được |
| Thể tích | Tự tính | tự tính từ Dài, Rộng, Cao (có lưu) | - | Luôn sửa được |
| Khối lượng | Người dùng nhập | - | - | Luôn sửa được |
| Kiện sản phẩm | Người dùng nhập | - | - | Luôn sửa được |
| Thẻ sản phẩm bổ sung | Người dùng nhập | - | - | Luôn sửa được |
| Hình ảnh | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng hiện có | Tự tính | tự tính từ Lot id, Owner id, Package id, From date | - | Luôn sửa được |
| Số lượng dự báo | Tự tính | tự tính từ Lot id, Owner id, Package id, From date | - | Luôn sửa được |
| Số lượng có thể sử dụng | Tự tính | tự tính từ Lot id, Owner id, Package id, From date | - | Luôn sửa được |
| Nhập hàng | Tự tính | tự tính từ Lot id, Owner id, Package id, From date | - | Luôn sửa được |
| Xuất hàng | Tự tính | tự tính từ Lot id, Owner id, Package id, From date | - | Luôn sửa được |
| Số lượng dịch chuyển nhập kho | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng dịch chuyển xuất kho | Tự tính | tự tính | - | Luôn sửa được |
| Quy tắc tái đặt hàng | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng tái đặt hàng tối thiểu | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng tái đặt hàng tối đa | Tự tính | tự tính | - | Luôn sửa được |
| Hiện nút trạng thái SL hiện có | Tự tính | tự tính từ Mẫu sản phẩm | - | Luôn sửa được |
| Hiển thị nút trạng thái SL dự báo | Tự tính | tự tính từ Mẫu sản phẩm | - | Luôn sửa được |
| Cảnh báo cập nhật giá tiêu chuẩn | Tự tính | điền khi đổi Chi phí; tự tính | - | Luôn sửa được |
| # Danh mục vật tư | Tự tính | tự tính | - | Luôn sửa được |
| # BoM được sử dụng | Tự tính | tự tính | - | Luôn sửa được |
| Đã sản xuất | Tự tính | tự tính | - | Luôn sửa được |
| Đã mua | Tự tính | tự tính | - | Luôn sửa được |
| Chi phí trung bình | Tự tính | tự tính từ Lớp giá trị tồn kho, To date, Company | - | Luôn sửa được |
| Tổng giá trị | Tự tính | tự tính từ Lớp giá trị tồn kho, To date, Company | - | Luôn sửa được |
| Tiền tệ định giá | Tự tính | tự tính từ Lớp giá trị tồn kho, To date, Company | - | Luôn sửa được |
| Phương pháp tính chi phí | Tự lấy | lấy từ chứng từ liên quan | - | Không sửa tay (tự tính hoặc tự lấy) |
| Dài | Người dùng nhập | - | - | Luôn sửa được |
| Rộng | Người dùng nhập | - | - | Luôn sửa được |
| Cao | Người dùng nhập | - | - | Luôn sửa được |
| SF | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Thể tích chất xếp | Tự tính | tự tính từ Thể tích, SF (có lưu) | - | Luôn sửa được |
| Đã bán | Tự tính | tự tính | - | Luôn sửa được |
| Brand | Người dùng nhập | - | - | Luôn sửa được |
| Color | Người dùng nhập | - | - | Luôn sửa được |
| Model | Người dùng nhập | - | - | Luôn sửa được |
| Year | Người dùng nhập | - | - | Luôn sửa được |
| Is Machine | Người dùng nhập | - | - | Luôn sửa được |
| Machine Repair Request | Hệ thống điền | - | - | Không sửa tay |
| BOQ Type | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của BOQ Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Machinery / Equipment | Thiết bị máy móc |
| Worker / Resource | Nhân sự / Nguồn lực |
| Work Cost Package | Gói chi phí công việc |
| Subcontract | Thuê ngoài |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- SF: mặc định 1
- Mẫu sản phẩm: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Chi phí: hệ thống điền Cảnh báo cập nhật giá tiêu chuẩn

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Mã tham chiếu nội bộ (gán thêm khi lưu mới), Chỉ số kết hợp, Thể tích, Ảnh biến thể 1024 có thể thu phóng, Ghi ngày, Thể tích chất xếp

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Print Labels | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| the product template. | luôn hiện | - | Chuẩn Odoo | có |
| Configure tags | luôn hiện | - | - | có |
| generate_default_code | luôn hiện | - | Tùy chỉnh Xboss | có |
| Update Quantity | ẩn khi theo điều kiện trên màn hình | Administrator | Chuẩn Odoo | chưa lập |
| Replenish | ẩn khi theo điều kiện trên màn hình | User | - | có |
| Putaway Rules | ẩn khi theo điều kiện trên màn hình | stock multi locations | Chuẩn Odoo | chưa lập |
| action_update_quantity_on_hand | ẩn khi không Hiện nút trạng thái SL hiện có | - | Chuẩn Odoo | chưa lập |
| action_product_forecast_report | ẩn khi không Hiển thị nút trạng thái SL dự báo | - | Chuẩn Odoo | chưa lập |
| action_view_stock_move_lines | ẩn khi theo điều kiện trên màn hình | User | Chuẩn Odoo | có |
| action_view_orderpoints | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| action_open_product_lot | ẩn khi theo điều kiện trên màn hình | production lot | Chuẩn Odoo | chưa lập |
| action_view_related_putaway_rules | ẩn khi theo điều kiện trên màn hình | stock multi locations | Chuẩn Odoo | chưa lập |
| Storage Capacities | ẩn khi theo điều kiện trên màn hình | stock storage categories | Chuẩn Odoo | có |
| %(action_view_inventory_tree)d | luôn hiện | - | - | có |
| History | luôn hiện | - | - | có |
| Replenishment | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Locations | ẩn khi Số lượng hiện có là 0 | stock multi locations | - | có |
| Forecast | ẩn khi Nhập hàng là 0 và Xuất hàng là 0 | - | Chuẩn Odoo | chưa lập |
| action_view_bom | ẩn khi theo điều kiện trên màn hình | User | Chuẩn Odoo | chưa lập |
| action_used_in_bom | ẩn khi theo điều kiện trên màn hình | User | Chuẩn Odoo | chưa lập |
| action_view_mos | ẩn khi theo điều kiện trên màn hình | User | Chuẩn Odoo | chưa lập |
| action_view_po | ẩn khi theo điều kiện trên màn hình | User | Chuẩn Odoo | chưa lập |
| %(stock_valuation_layer_action)d | ẩn khi Phương pháp tính chi phí khác average | - | - | có |
| %(stock_valuation_layer_report_action)d | ẩn khi Phương pháp tính chi phí khác fifo | - | - | có |
| action_view_sales | ẩn khi theo điều kiện trên màn hình | User: Own Documents Only | Chuẩn Odoo | có |
| Repair Request | luôn hiện | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Tạo mã mặc định trên Biến thể Sản phẩm
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra xem Danh mục sản phẩm có được cấu hình để tạo mã mặc định hay không.
  2. Nếu Danh mục sản phẩm không được cấu hình để tạo mã mặc định, hệ thống bỏ qua.
  3. Nếu Danh mục sản phẩm được cấu hình, hệ thống lấy mã mặc định tiếp theo từ Danh mục sản phẩm.
  4. Hệ thống cập nhật Mã mặc định của Sản phẩm với giá trị vừa lấy được.
- Dữ liệu tự lấy: Mã mặc định lấy từ Danh mục sản phẩm
- Kết quả: Mã mặc định đổi giá trị; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Repair Request
- Kích hoạt: nút Repair Request trên Biến thể Sản phẩm
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở giao diện hỗ trợ sửa chữa với bộ lọc sản phẩm hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu trường Loại chi tiết được thay đổi và giá trị mới không phải là Cho vay.
  2. Nếu sản phẩm có loại là Cho vay, hệ thống tìm kiếm Loại lãi suất liên quan.
  3. Nếu tìm thấy Loại lãi suất liên quan, hệ thống báo lỗi: "The product '[Tên sản phẩm]' is referenced by the Interest Rate Type '[Tên loại lãi suất]', hence you may not be able to modify its type. If you still want to do it, you need to remove it from the interest rate type first."
  4. Nếu không có lỗi, hệ thống thực hiện cập nhật các thông tin sau:
     - Nếu loại sản phẩm thay đổi và không phải là Dịch vụ, hệ thống đặt Trạng thái theo dõi dịch vụ thành Không và xóa liên kết Dự án.
     - Nếu giá chuẩn thay đổi và phương thức tính giá không phải là FIFO, hệ thống cập nhật giá chuẩn.
     - Nếu trạng thái hoạt động thay đổi, hệ thống cập nhật trạng thái hoạt động cho các đơn đặt hàng và đơn đặt hàng biến thể.
     - Nếu sản phẩm thuộc loại sản phẩm chấm công, hệ thống ngăn chặn việc đóng hoặc xóa sản phẩm.
  5. Hệ thống tự động tạo mã mặc định nếu danh mục thay đổi và sản phẩm chưa có mã mặc định.
- Dữ liệu tự lấy: không có
- Kết quả: cập nhật các trường thay đổi; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không xác định [?]
- Điều kiện trước: không xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu sản phẩm chưa có mã mặc định và thuộc một danh mục sản phẩm.
  2. Hệ thống lấy mã mặc định tiếp theo từ danh mục sản phẩm.
  3. Hệ thống gán mã mặc định vào trường Mã mặc định của sản phẩm.
  4. Hệ thống thực hiện tạo mới sản phẩm với các giá trị đã được chuẩn hóa.
- Dữ liệu tự lấy: Mã mặc định lấy từ danh mục sản phẩm
- Kết quả: tạo mới sản phẩm ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút the product template. trên Biến thể Sản phẩm
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ mới hiển thị biểu mẫu của Sản phẩm mẫu tương ứng với Sản phẩm mẫu của biến thể.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Storage Capacities
- Kích hoạt: nút Storage Capacities trên Biến thể Sản phẩm
- Ai được chạy: nhóm quyền stock storage categories. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở giao diện xem dung lượng lưu trữ của loại danh mục hàng hóa
  2. Hệ thống lọc danh sách sản phẩm thuộc biến thể hiện tại
  3. Hệ thống ẩn loại gói hàng trong giao diện hiển thị
- Dữ liệu tự lấy: sản phẩm lấy từ biến thể hiện tại
- Kết quả: mở giao diện xem dung lượng lưu trữ; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem chi tiết dòng hàng trên Biến thể Sản phẩm
- Ai được chạy: User. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy hành động từ định danh `stock.stock_move_line_action`
  2. Hệ thống lọc dữ liệu dựa trên điều kiện sản phẩm trùng với ID của Biến thể Sản phẩm
  3. Hệ thống hiển thị hành động
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem báo cáo doanh số trên Biến thể Sản phẩm
- Ai được chạy: User: Own Documents Only. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách các sản phẩm tương ứng với ID của sản phẩm hiện tại.
  2. Hệ thống mở báo cáo doanh số với bộ lọc sản phẩm thuộc danh sách đã lấy.
  3. Hệ thống thiết lập loại báo cáo là Pivot với chỉ số đo lường là số lượng đơn vị đo lường sản phẩm.
  4. Hệ thống thiết lập bộ lọc mặc định cho ngày bán hàng và giữ nguyên ID đang hoạt động.
- Dữ liệu tự lấy: sản phẩm lấy từ ID của sản phẩm hiện tại
- Kết quả: mở báo cáo doanh số ở trạng thái lọc theo sản phẩm; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Forecast, Print Labels, Putaway Rules, Replenishment, Update Quantity, action_open_product_lot, action_product_forecast_report, action_update_quantity_on_hand, action_used_in_bom, action_view_bom, action_view_mos, action_view_orderpoints, action_view_po, action_view_related_putaway_rules.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You can not delete product `%s`. Because it is used for import landed cost." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The Length must be greater than or equal to 0." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The Width must be greater than or equal to 0." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The Height must be greater than or equal to 0." | [?] |
| Lưu | "To delete a product, make sure all point of sale sessions are closed.  Deleting a product available in a session would be like attempting to snatch a hamburger from a customer’s hand mid-bite; chaos will ensue as ketchup and mayo go flying everywhere!" | [?] |
| Lưu | "The %s product is required by the Timesheets app and cannot be archived nor deleted." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Giá bán | Khóa khi theo điều kiện trên màn hình |
| Mã tham chiếu nội bộ | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Mẫu sản phẩm | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Mã vạch | Khóa khi luôn khóa trên một số màn hình |
| Giá trị thuộc tính | Khóa khi luôn khóa trên một số màn hình |
| Giá trị biến thể | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Phương pháp tính chi phí | Không sửa tay (tự tính hoặc tự lấy) |
| Machine Repair Request | Không sửa tay |

Thêm/Xóa:
*   Thêm: Chưa xác định [?]
*   Xóa: Chưa xác định [?]

Xóa chứng từ:
*   Chứng từ có thể bị xóa khi không thuộc loại sản phẩm yêu cầu bởi ứng dụng Timesheets.
*   Hệ thống kiểm tra tính duy nhất của Mã vạch khi thực hiện các thao tác liên quan.

> **Lưu ý:** Sản phẩm thuộc loại Timesheet không được lưu trữ hoặc xóa.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Khi thay đổi giá chuẩn của Biến thể Sản phẩm, hệ thống thực hiện các liên kết sau:

### Liên kết với Kế toán
Hệ thống tạo Bút toán và cập nhật Lớp giá trị tồn kho khi có sự thay đổi về giá chuẩn.
*   Bút toán: Hệ thống tạo Bút toán dựa trên cấu hình của trường Tài khoản nợ và Tài khoản có [Code].
*   Lớp giá trị tồn kho: Hệ thống cập nhật dữ liệu vào Lớp giá trị tồn kho [Code].

### Liên kết với Kho
Hệ thống cập nhật Lớp giá trị tồn kho khi giá chuẩn của Biến thể Sản phẩm thay đổi.

Các thông tin về việc phát sinh sang phân hệ Dự án và Lương chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [UI]

### Pricelist
Mở tại: Không có.
Người xem: Không có.
Tham số lọc: Không có.
Nguồn dữ liệu: Không có.
Điều kiện chọn dòng: Không có.
Định dạng: PDF.
Khổ giấy: Không có.
In nhiều bản ghi: Không có.
Ngôn ngữ in: Không có.
Lưu bản in thành tệp đính kèm: Không có.

### Product Label (ZPL)
Mở tại: Không có.
Người xem: Không có.
Tham số lọc: Không có.
Nguồn dữ liệu: Không có.
Điều kiện chọn dòng: Không có.
Định dạng: Văn bản.
Khổ giấy: Không có.
In nhiều bản ghi: Không có.
Ngôn ngữ in: Không có.
Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Settings | có | có | có | có |
| account readonly | có | - | - | - |
| Billing Administrator | có | có | có | có |
| User | có | - | - | - |
| Administrator | có | có | có | có |
| Administrator | có | có | có | có |
| User | có | - | - | - |
| Administrator | có | có | có | có |
| purchase user | có | - | - | - |
| Administrator | có | có | có | có |
| pos user | có | - | - | - |
| pos manager | có | có | có | có |
| User: Own Documents Only | có | - | - | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ các nhóm người dùng; nếu người dùng thuộc nhiều nhóm, hệ thống sẽ gộp quyền của tất cả các nhóm đó. Quy tắc lọc bản ghi toàn cục yêu cầu thỏa mãn đồng thời tất cả các điều kiện, trong khi quy tắc lọc theo nhóm chỉ cần thỏa mãn một trong các điều kiện.
Đối với dữ liệu đa công ty, hệ thống có trường công ty và quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các trường, nút và menu sẽ bị ẩn hoặc hiển thị dựa trên nhóm người dùng được gán. Một số chức năng được thực thi vượt phân quyền để đảm bảo tính toàn vẹn của dữ liệu hệ thống.
Các vai trò quản trị như Quản trị viên hệ thống, Quản trị kho, Quản trị mua hàng và Quản trị bán hàng có quyền đọc, ghi, tạo và xóa dữ liệu sản phẩm. Các vai trò nhân viên bán hàng, nhân viên kho và nhân viên mua hàng chỉ có quyền đọc dữ liệu sản phẩm.
> **Lưu ý:** Các chức năng kiểm tra mã vạch trùng lặp, tính toán giá và xử lý dữ liệu FIFO được hệ thống thực thi tự động để đảm bảo tính chính xác của dữ liệu sản phẩm.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Tài liệu | Danh sách dòng con của chứng từ | Tài liệu sản phẩm |
| Kiện sản phẩm | Danh sách dòng con của chứng từ | Bao bì sản phẩm |
| Số lượng tồn kho | Danh sách dòng con của chứng từ | Số lượng |
| Dịch chuyển tồn kho | Danh sách dòng con của chứng từ | Dịch chuyển kho |
| Quy tắc tồn kho tối thiểu | Danh sách dòng con của chứng từ | Quy tắc tồn kho tối thiểu |
| Quy tắc lưu kho | Danh sách dòng con của chứng từ | Quy tắc lưu kho |
| Sức chứa danh mục lưu kho | Danh sách dòng con của chứng từ | Sức chứa danh mục lưu kho |
| Biến thể sản phẩm BoM | Danh sách dòng con của chứng từ | Danh mục vật tư |
| Thành phần BoM | Danh sách dòng con của chứng từ | Dòng danh mục vật tư |
| Lớp giá trị tồn kho | Danh sách dòng con của chứng từ | Lớp giá trị kho |
| Chi tiết đơn mua hàng | Danh sách dòng con của chứng từ | Dòng đơn mua |
| Machine Repair Request | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/master_data/product_product.md](../../_tech/master_data/product_product.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
