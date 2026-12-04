---
title: Sổ nhật ký mua hàng (S03a3-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a3-DN
report_id: l10n_vn_xb_account_reports_tt200:l10n_vn.s03a3dn
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ nhật ký mua hàng (S03a3-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Sổ nhật ký mua hàng (S03a3-DN) dùng để theo dõi và tổng hợp các nghiệp vụ mua hàng phát sinh trong một khoảng thời gian nhất định. Kế toán sử dụng báo cáo này để kiểm tra tính chính xác của các bút toán mua hàng và đối chiếu với sổ chi tiết. Dữ liệu của báo cáo được lấy từ các bút toán thuộc loại mua hàng trong các sổ nhật ký tương ứng.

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
| Công ty (khóa, không sửa được trên form; ẩn theo điều kiện) | Công ty đang chọn | Lọc theo Công ty | Lọc dữ liệu theo Công ty. |
| Journals | [?] | [?] | [?] |
| Start Date | 01/01 của năm khi hệ thống khởi động lần cuối | [?] | [?] |
| End Date | Hôm nay | [?] | [?] |
| Bút toán đích | posted | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Công ty và Bút toán đích: Hệ thống mặc định lọc theo Công ty đang chọn và chỉ lấy các Bút toán đã ghi sổ (posted). Để tránh bỏ sót dữ liệu, cần kiểm tra xem các bút toán chưa ghi sổ có cần được bao gồm trong báo cáo hay không.
*   Ngày bắt đầu và Ngày kết thúc: Hệ thống mặc định lấy từ ngày 01/01 của năm khi hệ thống khởi động lần cuối đến ngày hiện tại. Người dùng cần chọn lại khoảng thời gian cụ thể nếu muốn xem dữ liệu của một tháng hoặc một quý nhất định để tránh dữ liệu quá lớn gây chậm hệ thống.
*   Journals: Chưa xác định [?] cách hệ thống lọc và ảnh hưởng của nó đến dữ liệu. Người dùng cần kiểm tra lại các tùy chọn sổ nhật ký khi chọn lọc.

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các bút toán kế toán dựa trên các trường chọn trong báo cáo.
*   Lọc dữ liệu theo khoảng ngày từ trường Ngày bắt đầu đến Ngày kết thúc.
*   Lọc dữ liệu theo Công ty dựa trên trường Công ty.
*   Lọc dữ liệu theo loại bút toán dựa trên trường Loại bút toán.
*   Lọc dữ liệu theo các sổ nhật ký được chọn trong trường Sổ nhật ký.
*   Chưa xác định [?] điều kiện loại bỏ dòng dữ liệu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng thông tin định dạng ngày bắt đầu và ngày kết thúc. Nội dung báo cáo được chia thành các dòng dữ liệu dựa trên các bút toán thuộc nhật ký mua hàng trong khoảng thời gian được chọn. Các dòng dữ liệu được sắp xếp theo thứ tự thời gian. Dòng tổng nằm ở cuối báo cáo.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số chứng từ | Reference | `name` | Số của chứng từ | Lấy từ trường Số chứng từ (`name`) | Số của bút toán (`name`) |
| Ngày chứng từ | Date | `date` | Ngày lập chứng từ | Lấy từ trường Ngày chứng từ (`date`) | Ngày của bút toán (`date`) |
| Diễn giải | Label | `memo` | Nội dung diễn giải | Lấy từ trường Diễn giải (`memo`) | Diễn giải của bút toán (`memo`) |
| Số tiền | Amount | `amount` | Tổng số tiền | Tổng các dòng con của chứng từ | Số tiền của bút toán (`amount`) |

Số liệu minh họa:

| Số chứng từ | Ngày chứng từ | Diễn giải | Số tiền |
| :--- | :--- | :--- | :--- |
| DN/001 | 01/01/2024 | Mua văn phòng phẩm | 1.000.000 |
| DN/002 | 02/01/2024 | Mua máy tính | 20.000.000 |

Kiểm tra phép tính:
1.000.000 + 20.000.000 = 21.000.000 (Tổng cộng)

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

#### Vì sao báo cáo thiếu dữ liệu của các bút toán chưa ghi sổ?
Hệ thống mặc định lọc theo trạng thái Bút toán đích là posted. Người dùng cần kiểm tra xem các bút toán chưa ghi sổ có cần được bao gồm trong báo cáo hay không.

#### Vì sao báo cáo hiển thị quá nhiều dữ liệu gây chậm hệ thống?
Hệ thống mặc định lấy dữ liệu từ ngày 01/01 của năm khi hệ thống khởi động lần cuối đến ngày hiện tại. Người dùng cần chọn lại khoảng thời gian cụ thể để xem dữ liệu của một tháng hoặc một quý nhất định.

#### Vì sao báo cáo thiếu dữ liệu từ các sổ nhật ký khác?
Cách hệ thống lọc sổ nhật ký hiện chưa xác định [?]. Người dùng cần kiểm tra lại các tùy chọn sổ nhật ký khi chọn lọc.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-259 | Giá trị mặc định của ngày được tính một lần khi hệ thống khởi động lại, không phải khi mở màn hình | Đầu năm hoặc đầu tháng dễ chạy báo cáo với ngày của kỳ trước | Trung bình | [Code] |
| HT-KT-260 | Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy | Số phát sinh và số dư bị cộng thừa bút toán đã hủy | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
