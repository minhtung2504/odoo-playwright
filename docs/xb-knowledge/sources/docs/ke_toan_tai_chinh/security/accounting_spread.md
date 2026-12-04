# Phân quyền: Bảng phân bổ chi phí và doanh thu

Lĩnh vực: Kế toán – Tài chính · Nguồn: quyền truy cập và quy tắc đa công ty của chức năng phân bổ.

## 1. Nhóm quyền dùng

| Nhóm | Tên trên giao diện | Dành cho | Quyền chính |
|---|---|---|---|
| Kế toán hóa đơn (Billing) | Nhân viên xem chứng từ | Nhân viên kế toán công nợ | Xem bảng phân bổ, dòng phân bổ, mẫu |
| Quản lý kế toán (Accounting Adviser) | Quản lý | Trưởng kế toán | Toàn quyền: tạo, sửa, xóa bảng, dòng và mẫu; tính lại; hoàn tác; cấu hình công ty |
| Người dùng cơ bản (Internal user) | Mọi người dùng nội bộ | Mọi nhân viên có tài khoản | Mở cửa sổ liên kết dòng hóa đơn; tạo bảng qua cửa sổ này |

*Ghi chú:* tên nhóm trên giao diện có thể khác với tên trong mã nguồn. Cần kiểm tra trên màn hình thật.

## 2. Ma trận quyền theo chứng từ

| Chứng từ | Kế toán hóa đơn | Quản lý kế toán |
|---|---|---|
| Bảng phân bổ | Xem | Tạo, sửa, xóa (khi không có bút toán đã ghi sổ) |
| Dòng phân bổ | Xem | Tạo bút toán, mở bút toán, xóa bút toán |
| Mẫu phân bổ | Xem | Tạo, sửa, xóa |
| Dòng tự động gắn mẫu | Xem | Tạo, sửa, xóa |
| Cửa sổ liên kết dòng hóa đơn | Dùng được | Dùng được |
| Cấu hình phân bổ của công ty (tab) | Không thấy | Sửa |
| Hoàn tác phân bổ, tính lại toàn bộ, gỡ liên kết | Không thấy nút | Dùng được |

## 3. Quy tắc đa công ty
- Bảng phân bổ và mẫu chỉ hiện với công ty đang chọn, hoặc mẫu không gán công ty.
- Cửa sổ liên kết chỉ hiện các bảng cùng công ty với hóa đơn.
