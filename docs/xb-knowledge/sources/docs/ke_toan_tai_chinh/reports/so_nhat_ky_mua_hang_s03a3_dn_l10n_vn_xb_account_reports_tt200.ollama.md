---
title: Sổ nhật ký mua hàng (S03a3-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a3-DN
report_id: l10n_vn_xb_account_reports_tt200:l10n_vn.s03a3dn
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Sổ nhật ký mua hàng (S03a3-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ nhật ký mua hàng (S03a3-DN) được sử dụng để theo dõi và tổng hợp các nghiệp vụ mua hàng phát sinh trong một khoảng thời gian nhất định. Nhân viên kế toán sử dụng báo cáo này để kiểm tra tính chính xác của các bút toán mua hàng và đối chiếu với sổ chi tiết. Dữ liệu của báo cáo được trích xuất từ các bút toán có liên quan đến các loại tài khoản và nhật ký được chọn trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print | Không kiểm tra | - |
| Xuất Excel | Print Excel | Ngày bắt đầu và Ngày kết thúc | - |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty (khóa, không sửa được trên form; ẩn theo điều kiện) | Công ty đang chọn | Lọc theo Công ty | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh, dòng tổng và cột hiển thị. |
| Journals | [?] | [?] | [?] |
| Start Date | 01/01 của năm khi hệ thống khởi động lần cuối | [?] | [?] |
| End Date | Hôm nay | [?] | [?] |
| Bút toán đích | posted | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Công ty và Bút toán đích: Khi chọn một Công ty và trạng thái Bút toán đích là Đã ghi sổ, hệ thống lọc theo Công ty và trạng thái bút toán. Kết quả ảnh hưởng đến số dư đầu kỳ, dòng phát sinh, dòng tổng và cột hiển thị. Để tránh sai sót, cần đảm bảo dữ liệu đã được ghi sổ trong đúng Công ty mục tiêu.
*   Ngày bắt đầu và Ngày kết thúc: Hệ thống mặc định Ngày bắt đầu là ngày 01/01 của năm khi hệ thống khởi động lần cuối và Ngày kết thúc là hôm nay. Việc không thay đổi ngày có thể khiến báo cáo hiển thị dữ liệu của cả năm hoặc thiếu dữ liệu nếu không chọn đúng khoảng thời gian cần thiết.
*   Journals: Chưa xác định [?] cách hệ thống lọc và ảnh hưởng của bộ lọc này.
*   Bút toán đích: Chưa xác định [?] cách hệ thống lọc và ảnh hưởng của bộ lọc này.

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các bút toán có trong danh sách chọn của sổ nhật ký.
*   Lọc dữ liệu theo khoảng ngày từ trường Ngày bắt đầu đến Ngày kết thúc.
*   Lọc dữ liệu theo Công ty.
*   Lọc dữ liệu theo loại bút toán (nếu có) dựa trên loại tài khoản được chọn.
*   Chỉ lấy các bút toán thuộc loại tài khoản được chọn trong cấu hình.
*   Chưa xác định [?] điều kiện loại bỏ dòng cụ thể.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng thông tin chung bao gồm:
*   Ngày bắt đầu
*   Ngày kết thúc
*   Nhật ký
*   Bút toán mục tiêu
*   Công ty

Báo cáo được chia thành các khối dữ liệu dựa trên các bút toán phát sinh trong khoảng thời gian và nhật ký được chọn. Các dòng dữ liệu hiển thị chi tiết các bút toán mua hàng.

Thứ tự sắp xếp các dòng dữ liệu dựa trên Ngày và Số tham chiếu của bút toán.

Dòng tổng được hiển thị ở cuối báo cáo để tổng hợp dữ liệu.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-259)?
Giá trị mặc định của ngày được tính một lần khi hệ thống khởi động lại, không phải khi mở màn hình. Đầu năm hoặc đầu tháng dễ chạy báo cáo với ngày của kỳ trước. Xem mục 13.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-260)?
Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy. Số phát sinh và số dư bị cộng thừa bút toán đã hủy. Xem mục 13.

#### Vì sao báo cáo hiển thị dữ liệu của cả năm hoặc thiếu dữ liệu?
Do hệ thống mặc định Ngày bắt đầu là ngày 01/01 của năm khi hệ thống khởi động lần cuối và Ngày kết thúc là hôm nay. Người dùng cần chọn đúng khoảng thời gian cần thiết.

#### Vì sao báo cáo hiển thị số liệu khác nhau khi chọn Công ty và trạng thái Bút toán đích?
Hệ thống lọc theo Công ty và trạng thái bút toán. Kết quả ảnh hưởng đến số dư đầu kỳ, dòng phát sinh, dòng tổng và cột hiển thị.

#### Vì sao báo cáo thiếu dòng nếu không chọn đúng khoảng thời gian?
Hệ thống mặc định Ngày bắt đầu là ngày 01/01 của năm khi hệ thống khởi động lần cuối và Ngày kết thúc là hôm nay.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-259 | Giá trị mặc định của ngày được tính một lần khi hệ thống khởi động lại, không phải khi mở màn hình | Đầu năm hoặc đầu tháng dễ chạy báo cáo với ngày của kỳ trước | Trung bình | [Code] |
| HT-KT-260 | Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy | Số phát sinh và số dư bị cộng thừa bút toán đã hủy | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
