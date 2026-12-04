---
title: Sổ quỹ của tài khoản 1111
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:s07dn_cc1_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Sổ quỹ của tài khoản 1111

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ quỹ của tài khoản 1111.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ quỹ của tài khoản 1111 dùng để theo dõi biến động dòng tiền và số dư của tài khoản tiền mặt. Nhân viên kế toán sử dụng báo cáo này để đối soát số dư thực tế với sổ sách. Hệ thống lấy dữ liệu từ các chứng từ kế toán liên quan đến tài khoản 1111.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ quỹ của tài khoản 1111 | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |
| So sánh kỳ | không |
| Mở rộng tất cả | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào
* Lấy từ các bút toán có loại tài khoản là 1111.
* Lấy các bút toán thuộc công ty được chọn trong bộ lọc.
* Lấy các bút toán trong khoảng ngày được chọn trong bộ lọc.
* Lấy các bút toán có trạng thái đã xác nhận.
* Loại bỏ các bút toán không thuộc loại tài khoản 1111.
* Loại bỏ các bút toán không thuộc công ty được chọn.
* Loại bỏ các bút toán nằm ngoài khoảng ngày được chọn.
* Loại bỏ các bút toán chưa được xác nhận.
* Dữ liệu hiển thị phụ thuộc vào chế độ chọn trong bộ lọc: nếu chọn chế độ kỳ thì lấy dữ liệu theo kỳ, nếu không chọn thì lấy dữ liệu theo ngày. [Code]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các dòng nghiệp vụ liên quan đến tài khoản 1111. Nội dung báo cáo được chia thành các nhóm dựa trên loại dòng dữ liệu.

Hệ thống sắp xếp các dòng theo thứ tự thời gian. Các dòng tổng được hiển thị tại vị trí cuối cùng của mỗi nhóm hoặc cuối báo cáo tùy thuộc vào cấu hình lọc.

Báo cáo hỗ trợ hai chế độ hiển thị:
- Chế độ kỳ: Hiển thị dữ liệu tổng hợp theo giai đoạn.
- Chế độ ngày: Hiển thị dữ liệu chi tiết theo từng ngày.

> **Lưu ý:** Hệ thống tự động xác định chế độ hiển thị dựa trên cấu hình lựa chọn của người dùng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày CT | Doc. Date | `voucher_date` | [?] | [?] | [?] | [?] |
| Mã CT | Doc. Code | `voucher_code` | [?] | [?] | [?] | [?] |
| Số CT | Doc. No. | `voucher_number` | [?] | [?] | [?] | [?] |
| Mã khách | Partner Code | `partner_code` | [?] | [?] | [?] | [?] |
| Tên khách hàng | Customer Name | `partner_name` | [?] | [?] | [?] | [?] |
| Diễn giải | Description | `description` | [?] | Lấy từ trường Diễn giải (description) | Diễn giải của bút toán (description) | [Code] |
| Phát sinh nợ | Debit | `debit` | [?] | [?] | [?] | [?] |
| Phát sinh có | Credit | `credit` | [?] | [?] | [?] | [?] |
| Số dư | Balance | `balance` | [?] | [?] | [?] | [?] |
| Vụ việc | Incident | `incident` | [?] | [?] | [?] | [?] |
| Mã CT | Doc. Code | `project_code` | [?] | Lấy từ trường Mã CT (project_code). | Mã CT (project_code) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Đường dẫn menu: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ quỹ của tài khoản 1111

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

Số dư đầu kỳ: Chưa xác định [?].

Số dư cuối kỳ: Chưa xác định [?].

## 9. Ví dụ
[?] Chưa sinh được ví dụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ quỹ của tài khoản 1111 | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Diễn giải lấy từ đâu?
Lấy từ trường Diễn giải (description). Nguồn: Diễn giải của bút toán (description). Xem mục 7.

#### Cột Mã CT lấy từ đâu?
Lấy từ trường Mã CT (project_code). Nguồn: Mã CT. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-239)?
Hệ thống sử dụng quyền sudo để lấy cấu hình kế toán từ hệ thống, có thể gây rủi ro bảo mật nếu quyền truy cập bị kiểm soát không chặt chẽ. Người dùng không có quyền truy cập dữ liệu vẫn có thể xem được cấu hình hệ thống. Xem mục 13.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-240)?
Mã tài khoản 1111 được viết cứng trong điều kiện tìm kiếm dữ liệu báo cáo. Người dùng không thể thay đổi tài khoản báo cáo nếu mã tài khoản thay đổi hoặc khác với 1111. Xem mục 13.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu số dư đầu kỳ và cuối kỳ?
Số dư đầu kỳ và cuối kỳ chưa xác định [?].

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-239 | Hệ thống sử dụng quyền sudo để lấy cấu hình kế toán từ hệ thống, có thể gây rủi ro bảo mật nếu quyền truy cập bị kiểm soát không chặt chẽ. | Người dùng không có quyền truy cập dữ liệu vẫn có thể xem được cấu hình hệ thống. | Trung bình | [Code] |
| HT-KT-240 | Mã tài khoản 1111 được viết cứng trong điều kiện tìm kiếm dữ liệu báo cáo. | Người dùng không thể thay đổi tài khoản báo cáo nếu mã tài khoản thay đổi hoặc khác với 1111. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
