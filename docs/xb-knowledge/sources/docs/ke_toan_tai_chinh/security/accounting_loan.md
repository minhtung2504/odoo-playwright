# Phân quyền: Vay và cho vay

**Lĩnh vực:** Kế toán – Tài chính · **Nguồn:** cấu hình nhóm quyền và quyền truy cập của phân hệ.

## 1. Nhóm quyền

| Nhóm | Tên trên giao diện | Dành cho | Quyền chính |
|---|---|---|---|
| Loan Management / User | User | Nhân viên kế toán công nợ vay | Xem, tạo, sửa hợp đồng ở Nháp; xác nhận; xem thanh toán và lãi |
| Loan Management / Administrator | Administrator | Trưởng tài chính, quản trị | Mọi quyền của User; xem Báo cáo; quản lý Cấu hình Loan |

## 2. Ma trận quyền theo chứng từ

| Chứng từ | User | Administrator |
|---|---|---|
| Hợp đồng vay vào / cho vay | Xem, tạo, sửa (khi Nháp), xác nhận | Như User |
| Giải ngân, thu hồi gốc, lãi | Xem, ghi nhận thanh toán | Như User |
| Báo cáo Loan Analysis | Không thấy | Xem |
| Cấu hình Loan (sổ, tài khoản, loại lãi suất) | Không thấy | Quản lý |

*Ghi chú:* ma trận trên suy từ nhóm quyền gắn với menu và giao diện. Ma trận CRUD đầy đủ (tạo/đọc/sửa/xóa từng model) nằm trong file quyền truy cập của phân hệ và chưa được đối chiếu trong tài liệu này. Cần BA kiểm tra lại.
