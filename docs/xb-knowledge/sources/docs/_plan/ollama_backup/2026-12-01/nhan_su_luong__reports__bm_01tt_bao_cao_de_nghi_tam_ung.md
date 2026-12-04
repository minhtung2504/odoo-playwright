---
title: BM.01TT - Báo cáo đề nghị tạm ứng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_approval_report:advance_request_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# BM.01TT - Báo cáo đề nghị tạm ứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo đề nghị tạm ứng được sử dụng để tổng hợp và trình duyệt các yêu cầu tạm ứng của nhân viên. Bộ phận nhân sự hoặc kế toán sử dụng báo cáo này để kiểm soát danh sách các khoản tạm ứng đang chờ phê duyệt hoặc đã được phê duyệt. Dữ liệu báo cáo được lấy từ các chứng từ đề nghị tạm ứng trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo đề nghị tạm ứng được in từ chứng từ đề nghị tạm ứng.
Hệ thống duyệt qua danh sách các chứng từ được chọn để sinh ra các dòng dữ liệu tương ứng với từng chứng từ.
Mẫu in hiển thị các dòng con dựa trên danh sách dòng của từng chứng từ.
Dòng con được hiển thị dựa trên điều kiện `not o._report_get_analytic_account_name(check_in_line=True) and line.analytic_distribution and line_analytic_name`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề hiển thị thông tin chung của chứng từ bao gồm:
- Số thứ tự
- Tên nhân viên
- Tên công việc
- Tên phòng ban
- Số tiền
- Nhãn
- Tên tài khoản phân tích
- Ngày đến hạn tối thiểu

#### Phần thân
Báo cáo hiển thị danh sách các dòng chi tiết của chứng từ. Các dòng được sắp xếp theo thứ tự chứng từ được chọn. Mỗi dòng bao gồm các thông tin:
- Số thứ tự
- Diễn giải
- Tên tài khoản phân tích
- Số tiền

#### Phần cuối
Báo cáo hiển thị dòng tổng cộng cho cột Số tiền.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | STT | `t-out=stt` | Số thứ tự của dòng trong báo cáo. | Lấy từ biến stt. | Số thứ tự (stt) | [Code] |
| Ngày chứng từ | Ngày chứng từ | - | [?] | [?] | [?] | [?] |
| Số chứng từ | Số chứng từ | - | [?] | [?] | [?] | [?] |
| Diễn giải | Diễn giải | `t-field=line.name ; t-value=o._report_get_analytic_account_name(line.id) ; t-out=line_analytic_name` | [?] | [?] | [?] | [?] |
| Số tiền | Số tiền | `t-field=line.amount` | Số tiền của từng dòng chi tiết. | Lấy từ trường amount của dòng chi tiết. | Số tiền (line.amount) | [Code] |
| STT | STT | `t-out=stt` | [?] | [?] | [?] | [?] |
| Ngày chứng từ | Ngày chứng từ | - | [?] | [?] | [?] | [?] |
| Số chứng từ | Số chứng từ | - | [?] | [?] | [?] | [?] |
| Diễn giải | Diễn giải | `t-field=line.name ; t-value=o._report_get_analytic_account_name(line.id) ; t-out=line_analytic_name` | Cho biết diễn giải của từng dòng trong đề nghị tạm ứng. | Lấy giá trị từ hàm _report_get_analytic_account_name dựa trên ID của dòng. | Diễn giải của dòng (line.name) | [Code] |
| Số tiền | Số tiền | `t-field=line.amount` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo in không có số dư đầu kỳ và cuối kỳ.

Báo cáo in có dòng tổng. Dòng tổng này hiển thị giá trị của trường Số tiền (`o.amount`) cho từng chứng từ.

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tổng cộng | - | `o.amount` | Tổng số tiền của chứng từ | Lấy giá trị từ trường Số tiền của chứng từ | Số tiền (`o.amount`) |

## 9. Ví dụ
| STT | Ngày chứng từ | Số chứng từ | Diễn giải | Số tiền |
|---|---|---|---|---|
| 1 | 01/01/2024 | ADV/001 | Văn phòng phẩm | 500,000 |
| 2 | 01/01/2024 | ADV/001 | Thiết bị điện tử | 1,500,000 |
| **Tổng cộng** | | | | **2,000,000** |

Phép tính kiểm tra: 500,000 + 1,500,000 = 2,000,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy từ biến stt. Nguồn: Số thứ tự (stt). Xem mục 7.

#### Cột Số tiền lấy từ đâu?
Lấy từ trường amount của dòng chi tiết. Nguồn: Số tiền. Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy giá trị từ hàm _report_get_analytic_account_name dựa trên ID của dòng. Nguồn: Diễn giải của dòng. Xem mục 7.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo in không có số dư đầu kỳ và cuối kỳ.

#### Vì sao báo cáo có dòng tổng?
Dòng tổng hiển thị giá trị của trường Số tiền cho từng chứng từ.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn vì không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
