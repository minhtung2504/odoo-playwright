---
title: Lập kế hoạch
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_planning:report_planning_slot
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Lập kế hoạch

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Lập kế hoạch được sử dụng để quản lý và theo dõi các kế hoạch phân bổ nguồn lực trong hệ thống. Người quản lý hoặc bộ phận lập kế hoạch sử dụng báo cáo này để xem xét các kế hoạch đã được thiết lập từ các chứng từ lập kế hoạch. Báo cáo tổng hợp dữ liệu từ các bản ghi kế hoạch để phục vụ việc điều phối nguồn lực.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mẫu in báo cáo Lập kế hoạch được thiết lập dựa trên các quy tắc sau:

*   In từ mẫu Lịch trình.
*   Vòng lặp `resource in grouped_slots` sinh ra các dòng dữ liệu cho mỗi tài nguyên được nhóm theo vị trí.
*   Điều kiện `if` hiển thị tên tài nguyên (`resource.name`) khi có dữ liệu tài nguyên.
*   Dòng dữ liệu được lọc theo nhóm tài nguyên từ hàm `docs._group_slots_by_resource()`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị danh sách các ô kế hoạch được nhóm theo tài nguyên.

Phần đầu
Báo cáo hiển thị tiêu đề "Planning".

Phần thân
Báo cáo hiển thị danh sách các ô kế hoạch. Các dòng được sắp xếp theo thứ tự chứng từ được chọn. Các dòng được nhóm theo tài nguyên.

Phần cuối
Chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (trường) | - | `resource.name` | Cho biết tên tài nguyên. | Lấy từ trường resource.name. | Tên tài nguyên (resource.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Báo cáo Lập kế hoạch

Báo cáo Lập kế hoạch được sử dụng để xem danh sách các nguồn lực và các ô kế hoạch được phân bổ.

#### Xem trực tiếp trên màn hình
Hệ thống hiển thị danh sách các nguồn lực và các ô kế hoạch tương ứng.

#### In PDF
Báo cáo hiển thị danh sách các nguồn lực và các ô kế hoạch.
Không có dòng tổng riêng.

#### Xuất Excel
Báo cáo hiển thị danh sách các nguồn lực và các ô kế hoạch.

#### Bộ lọc
Báo cáo không có bộ lọc.

#### Ví dụ số liệu minh họa
Dữ liệu gốc:
- Nguồn lực: Nhân viên A
- Ô kế hoạch: Ô 1, Ô 2

Kết quả hiển thị:
- Nhân viên A: Ô 1, Ô 2

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nguồn lực | Resource | `resource.name` | Tên của nguồn lực | Lấy từ tên của nguồn lực | Tên của nguồn lực (`resource.name`) |
| Ô kế hoạch | Slot | `grouped_slots` | Danh sách các ô kế hoạch | Lấy từ danh sách các ô kế hoạch của nguồn lực | Danh sách các ô kế hoạch (`grouped_slots`) |

## 9. Ví dụ
Mức tin cậy: [Code]

### Lập kế hoạch

Báo cáo Lập kế hoạch hiển thị thông tin về các tài nguyên trong hệ thống.

#### Các bộ lọc
Hệ thống cho phép lọc dữ liệu dựa trên các điều kiện sau:
- Tên tài nguyên: Lọc các dòng có tên tài nguyên khớp với giá trị chọn.
- Trạng thái: Lọc theo trạng thái của tài nguyên.
- Ngày lập: Lọc theo khoảng thời gian lập kế hoạch.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không thay đổi.
- Dòng phát sinh: Lọc các dòng có tên tài nguyên và trạng thái khớp với điều kiện.
- Dòng tổng: Tổng hợp các dòng phát sinh sau khi lọc.
- Cuối kỳ: Không thay đổi.
- Cột hiển thị: Hiển thị cột tên tài nguyên.

#### Bảng cột


#### So sánh các loại xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị danh sách tài nguyên với cột tên tài nguyên.
- In PDF: Hiển thị danh sách tài nguyên với cột tên tài nguyên.
- Xuất Excel: Hiển thị danh sách tài nguyên với cột tên tài nguyên.

#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo Lập kế hoạch với bộ lọc mặc định.

| (trường) |
|---|
| Tài nguyên A |
| Tài nguyên B |

Kiểm tra: Tài nguyên A + Tài nguyên B = 2 dòng.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (trường) lấy từ đâu?
Lấy từ trường resource.name. Nguồn: Tên tài nguyên. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo hiển thị danh sách các nguồn lực và các ô kế hoạch tương ứng với chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo hiển thị danh sách các nguồn lực và các ô kế hoạch mà không có dòng tổng riêng.

#### Vì sao báo cáo hiển thị các ô kế hoạch của từng nguồn lực?
Báo cáo hiển thị danh sách các ô kế hoạch được phân bổ cho từng nguồn lực.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
