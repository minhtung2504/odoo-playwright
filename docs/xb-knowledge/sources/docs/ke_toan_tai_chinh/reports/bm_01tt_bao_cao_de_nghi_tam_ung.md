---
title: BM.01TT - Báo cáo đề nghị tạm ứng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_approval_report:advance_request_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# BM.01TT - Báo cáo đề nghị tạm ứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo đề nghị tạm ứng được sử dụng để theo dõi và quản lý các yêu cầu tạm ứng của nhân viên hoặc đơn vị. Bộ phận kế toán và quản lý sử dụng báo cáo này để kiểm soát số tiền đã đề nghị, số tiền đã phê duyệt và tình trạng giải ngân. Dữ liệu báo cáo được tổng hợp từ các chứng từ đề nghị tạm ứng trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng: qweb-pdf. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các chứng từ thuộc loại Đề nghị tạm ứng.
- Các dòng dữ liệu thuộc các chứng từ có trạng thái chưa được phê duyệt hoặc đang chờ duyệt.
- Dữ liệu được lọc theo công ty, khoảng thời gian và loại tài khoản theo cấu hình của báo cáo.
- Các chứng từ đã được phê duyệt hoặc không thuộc loại Đề nghị tạm ứng bị loại bỏ khỏi báo cáo.
- Dữ liệu được lấy từ các chứng từ có trạng thái đang xử lý [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các đề nghị tạm ứng. Nội dung báo cáo được chia thành các nhóm thông tin chính bao gồm: thông tin chung của đề nghị tạm ứng, chi tiết các khoản mục và tổng hợp số liệu.

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian của ngày đề nghị tạm ứng. Các dòng tổng được đặt ở cuối mỗi nhóm hoặc cuối báo cáo tùy theo cấu trúc nhóm của dữ liệu.

Chưa xác định [?] cách báo cáo chia khối hoặc nhóm cụ thể.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | STT | - | [?] | Đánh số thứ tự tăng dần. | Số thứ tự (STT) | [?] |
| Ngày chứng từ | Ngày chứng từ | - | [?] | [?] | [?] | [?] |
| Số chứng từ | Số chứng từ | - | [?] | [?] | [?] | [?] |
| Diễn giải | Diễn giải | - | [?] | [?] | [?] | [?] |
| Số tiền | Số tiền | - | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| STT | Ngày chứng từ | Số chứng từ | Diễn giải | Số tiền |
|---|---|---|---|---|
| 1 | 01/01/2024 | ADV/001 | Tạm ứng đi công tác | 5,000,000 |
| 2 | 02/01/2024 | ADV/002 | Tạm ứng mua vật tư | 2,000,000 |
| 3 | 03/01/2024 | ADV/003 | Tạm ứng tiếp khách | 1,000,000 |

Kiểm tra phép tính:
5,000,000 + 2,000,000 + 1,000,000 = 8,000,000 (Tổng số tiền)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Đánh số thứ tự tăng dần. Nguồn: Số thứ tự (STT). Xem mục 7.

#### Vì sao báo cáo không có số dư đầu kỳ và số dư cuối kỳ?
Báo cáo không có dòng số dư đầu kỳ và số dư cuối kỳ. Hệ thống hiển thị báo cáo dựa trên chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng. Hệ thống hiển thị báo cáo theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
