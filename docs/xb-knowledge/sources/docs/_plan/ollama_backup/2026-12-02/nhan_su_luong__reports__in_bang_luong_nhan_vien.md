---
title: In bảng lương nhân viên
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_payslip_report:hr.payroll.report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# In bảng lương nhân viên

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Lương → Báo cáo → In bảng lương nhân viên.
- Ai mở được: theo quyền xem mục cha.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để tổng hợp và in bảng lương nhân viên theo các mẫu quy định. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để kiểm tra dữ liệu chi trả lương, chi phí lương và các khoản trích theo quy định của pháp luật. Báo cáo lấy số liệu từ các chứng từ lương và các loại khoản lương đã được định nghĩa trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → In bảng lương nhân viên | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print | Không kiểm tra | Hệ thống hỗ trợ nhiều mẫu báo cáo khác nhau tùy thuộc vào cấu hình và loại báo cáo được chọn: |
| | | | - Bảng lương theo phòng ban |
| | | | - Bảng lương nhân viên |
| | | | - Bảng lương nhân viên qua ngân hàng |
| | | | - Bảng lương nhân viên qua ngân hàng không có phòng ban |
| | | | - Bảng tổng hợp lương (HRR4) |
| | | | - Bảng chi lương qua ngân hàng (HRR4) |
| | | | - Bảng tính chi tiết thuế TNCN (HRR4) |
| | | | - Danh sách chi phí công đoàn (HRR4) |
| | | | - Danh sách nộp BHXH (HRR4) |
| | | | - Các mẫu báo cáo này sử dụng các template khác nhau để hiển thị dữ liệu tương ứng. |
| | | | - Chưa xác định [?] sự khác biệt về định dạng số âm giữa các mẫu này. |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Mẫu báo cáo (ẩn theo điều kiện) | - | [?] | [?] |
| Mẫu in | - | [?] | [?] |
| Bảng lương (ẩn theo điều kiện) | - | [?] | [?] |
| Phiếu lương | - | [?] | [?] |
| Phòng ban | - | [?] | [?] |
| Bao gồm phòng ban cấp dưới? | Bật | [?] | [?] |
| Từ ngày | - | [?] | [?] |
| Đến ngày | - | [?] | [?] |
| Lọc trạng thái | all | [?] | [?] |
| Định dạng xuất | xlsx | [?] | [?] |
| Dùng chế độ bảng lương (ẩn theo điều kiện) | Tắt | [?] | [?] |
| Phương thức thanh toán | - | [?] | [?] |
| Lương đi ngân hàng (ẩn theo điều kiện) | - | [?] | [?] |
| Ngân hàng (ẩn theo điều kiện) | - | [?] | [?] |
| Công ty (ẩn theo điều kiện) | Công ty đang chọn | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Chọn "Bao gồm phòng ban cấp dưới" nhưng không chọn "Phòng ban": Hệ thống sẽ hiển thị tất cả nhân viên thuộc mọi phòng ban trong công ty thay vì chỉ tập trung vào một đơn vị cụ thể. Để tránh, cần chọn đúng phòng ban mục tiêu trước khi bật tùy chọn này.
*   Chọn "Từ ngày" và "Đến ngày" nhưng không lọc "Trạng thái": Hệ thống hiển thị tất cả các loại phiếu lương (đã duyệt, đang chờ, hủy) trong khoảng thời gian đó. Để tránh, cần chọn trạng thái "Đã duyệt" hoặc trạng thái tương ứng với mục đích báo cáo.
*   Chọn "Công ty" nhưng không chọn "Phòng ban": Hệ thống hiển thị toàn bộ nhân viên của công ty đó ở mọi phòng ban. Để tránh, cần chọn thêm phòng ban cụ thể nếu muốn xem dữ liệu chi tiết của một đơn vị.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ các chứng từ lương và các bút toán liên quan đến chi phí lương.
*   Hệ thống lọc các dòng dựa trên công ty, khoảng thời gian và trạng thái của chứng từ.
*   Dữ liệu được lọc theo loại tài khoản để phân loại các khoản mục lương khác nhau.
*   Các dòng không thuộc phạm vi báo cáo hoặc không có dữ liệu phát sinh trong khoảng thời gian chọn sẽ bị loại bỏ.
*   Chưa xác định [?] điều kiện loại trừ cụ thể cho các loại tài khoản không thuộc danh mục lương.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách chi phí lương theo phòng ban. Báo cáo chia thành các khối dữ liệu dựa trên cấu trúc phòng ban và các loại chi phí lương.

Thứ tự sắp xếp mặc định theo phòng ban. Các dòng tổng nằm ở cuối mỗi nhóm phòng ban.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Nhân viên (Employee) | Mã nhân viên (Employee ID) | Lương cơ bản (Base Salary) | Phụ cấp (Allowances) | Tổng lương (Total Salary) |
| - | - | - | - | - |
| Nguyễn Văn A | NV001 | 10,000,000 | 2,000,000 | 12,000,000 |
| Trần Thị B | NV002 | 15,000,000 | 1,000,000 | 16,000,000 |
| Lê Văn C | NV003 | 8,000,000 | 500,000 | 8,500,000 |

Kiểm tra phép tính:
10,000,000 + 2,000,000 = 12,000,000
15,000,000 + 1,000,000 = 16,000,000
8,000,000 + 500,000 = 8,500,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → In bảng lương nhân viên | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu nhân viên thuộc phòng ban cụ thể?
Người dùng chọn Bao gồm phòng ban cấp dưới nhưng chưa chọn Phòng ban. Hệ thống hiển thị toàn bộ nhân viên của công ty thay vì một đơn vị cụ thể.

#### Vì sao báo cáo hiển thị cả phiếu lương đã hủy?
Người dùng chọn Từ ngày và Đến ngày nhưng không lọc Trạng thái. Hệ thống hiển thị tất cả loại phiếu lương trong khoảng thời gian đó.

#### Vì sao báo cáo hiển thị nhân viên của tất cả phòng ban trong công ty?
Người dùng chọn Công ty nhưng không chọn Phòng ban. Hệ thống hiển thị toàn bộ nhân viên của công ty đó ở mọi phòng ban.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
