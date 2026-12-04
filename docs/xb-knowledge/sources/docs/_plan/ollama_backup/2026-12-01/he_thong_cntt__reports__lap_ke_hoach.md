---
title: Lập kế hoạch
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_planning:report_planning_slot
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Lập kế hoạch

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Lập kế hoạch được sử dụng để quản lý và theo dõi việc phân bổ nguồn lực trong hệ thống. Người quản lý hoặc bộ phận lập kế hoạch sử dụng báo cáo này để xem xét các kế hoạch đã được thiết lập. Dữ liệu báo cáo được lấy từ các chứng từ trong module Lập kế hoạch.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: qweb-pdf (kiểu báo cáo qweb-pdf). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu được đưa vào
*   Dữ liệu lấy từ các bản ghi trong danh mục Lô kế hoạch.
*   Hệ thống lấy các bản ghi thuộc công ty hiện tại.
*   Dữ liệu được lọc theo khoảng thời gian và loại tài khoản nếu có thiết lập.
*   Các bản ghi không thuộc trạng thái hoạt động hoặc không thuộc công ty hiện tại sẽ bị loại bỏ.
*   Dữ liệu được nhóm theo tài nguyên để hiển thị trong báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo Lập kế hoạch hiển thị danh sách các ô kế hoạch được nhóm theo tài nguyên.

Báo cáo chia thành các khối dựa trên tài nguyên. Mỗi khối hiển thị tên tài nguyên và danh sách các ô kế hoạch thuộc tài nguyên đó.

Thứ tự sắp xếp các ô kế hoạch trong mỗi nhóm được xác định bởi hàm nhóm ô kế hoạch theo tài nguyên.

Dòng tổng nằm ở cuối mỗi nhóm tài nguyên.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [?]

### Lập kế hoạch

Báo cáo Lập kế hoạch hiển thị các thông tin về kế hoạch thực hiện.

#### Bộ lọc
Hệ thống cho phép lọc dữ liệu dựa trên các điều kiện sau:
- Thời gian: Lọc các bản ghi trong khoảng thời gian được chọn.
- Trạng thái: Lọc theo trạng thái của bản ghi.
- Người lập: Lọc theo người tạo bản ghi.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Tổng hợp dữ liệu từ các bản ghi trước thời điểm bắt đầu của khoảng thời gian lọc.
- Dòng phát sinh: Chỉ hiển thị các bản ghi nằm trong khoảng thời gian lọc.
- Dòng tổng: Tổng hợp các giá trị của các bản ghi trong khoảng thời gian lọc.
- Cuối kỳ: Tổng hợp dữ liệu đến thời điểm kết thúc của khoảng thời gian lọc.
- Cột hiển thị: Các cột hiển thị dựa trên dữ liệu của các bản ghi thỏa mãn điều kiện lọc.

#### Bảng cột
Báo cáo không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo Lập kế hoạch.

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| - | - | - | - | - | - |
| - | - | - | - | - | - |
| - | - | - | - | - | - |
| - | - | - | - | - | - |

Phép tính kiểm tra:
- [?] + [?] = [?]

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Hệ thống in báo cáo dựa trên chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không hiển thị dòng tổng riêng cho báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
