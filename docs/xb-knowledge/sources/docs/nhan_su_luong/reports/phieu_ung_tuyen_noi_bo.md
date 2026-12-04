---
title: Phiếu ứng tuyển nội bộ
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_recruitment:action_print_phieu_ung_tuyen_noi_bo
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu ứng tuyển nội bộ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.7.10.38, source đọc được 17.0.7.10.37; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu ứng tuyển nội bộ được sử dụng để tổng hợp thông tin đăng ký và đánh giá của nhân viên khi ứng tuyển vào các vị trí nội bộ trong doanh nghiệp. Bộ phận Nhân sự và Quản lý trực tiếp sử dụng báo cáo này để xem xét năng lực, kinh nghiệm và sự phù hợp của ứng viên. Dữ liệu được trích xuất từ các thông tin trong chứng từ Phiếu ứng tuyển nội bộ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu 004_CC1_PHIEU_UNG_TUYEN_NOI_BO.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ ứng tuyển nội bộ.
*   Mỗi chứng từ được chọn ra các dòng tương ứng với kinh nghiệm, học vấn và các khóa đào tạo đã tham gia.
*   Các dòng con trong phần kinh nghiệm, học vấn và khóa đào tạo sẽ bị ẩn nếu không có dữ liệu tương ứng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Bao gồm các hàng tiêu đề cột và các ô gộp. Các thông tin hiển thị bao gồm:
- Vị trí ứng tuyển
- Họ và Tên:
- Mã số nhân viên:
- Chức danh hiện tại:
- Số điện thoại:
- Ngày gia nhập:
- Phòng/Ban:

Phần thân
Phần này hiển thị các nhóm dữ liệu dựa trên các vòng lặp và điều kiện hiển thị:

*   Công việc (4 cột): Hiển thị khi có dữ liệu trong danh sách kinh nghiệm.
    - Công việc
    - Nơi làm việc
    - Từ ngày
    - Đến ngày
*   TRÌNH ĐỘ CHUYÊN MÔN (4 cột): Hiển thị khi có dữ liệu trong danh sách giáo dục.
    - Bằng cấp
    - Chuyên ngành
    - Tên trường/Đơn vị Đào tạo
    - Thời gian
*   CÁC KHÓA ĐÀO TẠO ĐÃ THAM GIA (3 cột): Hiển thị khi có dữ liệu trong danh sách chứng chỉ.
    - CÁC KHÓA ĐÀO TẠO ĐÃ THAM GIA
    - Năm đào tạo
    - Đơn vị Đào tạo

Các thông tin bổ sung khác bao gồm:
- Điều gì thúc đẩy Anh/Chị ứng cử vào vị trí này?
- Hãy liệt kê những điểm mạnh và điểm yếu của Anh/Chị khi ứng cử vào vị trí này?
- Ý kiến nhận xét của Trưởng phòng/Ban về nhân viên ứng tuyển
- Kết quả công việc (bao gồm 6 tiêu chí đánh giá: 1. Kết quả công việc, 2. Kiến thức & kinh nghiệm chuyên môn, 3. Kỹ năng Quản trị/ Quản lý, 4. Thái độ, Hành vi, 5. Gắn kết đội ngũ, 6. Phối hợp công việc giữa các Bộ phận/Phòng/Ban, 7. Mức độ tiềm năng)
- Xác nhận của Nhân viên
- Phê duyệt bởiQuản lý trực tiếp
- Phê duyệt bởiTrưởng Phòng/Ban

Phần cuối
Bao gồm các thông tin về thời gian và trạng thái phê duyệt:
- Ngày tạo
- Ngày phê duyệt (bao gồm các mốc: QLTT, TPB, PHCNS)
- Nhân viên ứng tuyển
- Trạng thái phê duyệt (bao gồm các mốc: QLTT, TPB, PHCNS)

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Công việc | - | `line.name or ''` | Tên công việc ứng tuyển | Lấy từ trường Tên công việc trên phiếu ứng tuyển | Tên công việc (line.name) | [Code] |
| Nơi làm việc | - | `line.description or ''` | Mô tả vị trí công việc hoặc nội dung ứng tuyển. | Lấy giá trị từ trường Mô tả của dòng ứng tuyển. | Mô tả (line.description) | [Code] |
| Từ ngày | - | `line.date_start and data._tools_.format_date(line.date_start) or ''` | Thời điểm bắt đầu của phiếu ứng tuyển | Lấy giá trị từ trường Ngày bắt đầu của dòng. | Ngày bắt đầu (line.date_start) | [Code] |
| Đến ngày | - | `line.date_end and data._tools_.format_date(line.date_end) or ''` | Thời điểm kết thúc của phiếu ứng tuyển nội bộ | Lấy giá trị từ trường Ngày kết thúc của phiếu ứng tuyển nội bộ | Ngày kết thúc của phiếu ứng tuyển nội bộ (date_end) | [Code] |
| Bằng cấp | - | `line.description or ''` | [?] | [?] | [?] | [?] |
| Chuyên ngành | - | `line.major_id and line.major_id.name or ''` | [?] | [?] | [?] | [?] |
| Tên trường/Đơn vị Đào tạo | - | `line.name or ''` | [?] | [?] | [?] | [?] |
| Thời gian | - | `line.date_start and data._tools_.format_date(line.date_start) or ''` | Thời gian bắt đầu của ứng viên | Lấy giá trị từ trường Ngày bắt đầu của ứng viên. | Ngày bắt đầu của ứng viên (date_start) | [Code] |
| CÁC KHÓA ĐÀO TẠO ĐÃ THAM GIA | - | `line.name or ''` | [?] | [?] | [?] | [?] |
| Năm đào tạo | - | `line.date_start and line.date_start.strftime('%Y') or ''` | Năm đào tạo | Lấy năm từ ngày bắt đầu đào tạo. | Năm đào tạo (date_start) | [Code] |
| Đơn vị Đào tạo | - | `line.description or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Phiếu ứng tuyển nội bộ hiển thị danh sách các nội dung ứng tuyển của nhân viên trong nội bộ doanh nghiệp.

#### Các bộ lọc
- Đơn vị: Lọc danh sách theo đơn vị quản lý ứng tuyển.
- Nhân viên: Lọc danh sách theo nhân viên ứng tuyển.
- Ngày bắt đầu: Lọc danh sách theo thời điểm bắt đầu của phiếu ứng tuyển.
- Ngày kết thúc: Lọc danh sách theo thời điểm kết thúc của phiếu ứng tuyển.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không ảnh hưởng.
- Dòng phát sinh: Lọc các dòng ứng tuyển thuộc đơn vị, nhân viên và trong khoảng thời gian chọn.
- Dòng tổng: Không ảnh hưởng.
- Cuối kỳ: Không ảnh hưởng.
- Cột hiển thị: Không ảnh hưởng.

#### Bảng cột


#### So sánh cách xuất
- Xem trực tiếp trên màn hình: Hiển thị danh sách các dòng ứng tuyển với đầy đủ các cột thông tin.
- In PDF: Hiển thị danh sách các dòng ứng tuyển, định dạng theo mẫu báo cáo chuẩn.
- Xuất Excel: Hiển thị danh sách các dòng ứng tuyển, định dạng theo bảng tính.

#### Ví dụ số liệu minh họa
Bảng ví dụ cho báo cáo:

| Công việc | Nơi làm việc | Từ ngày | Đến ngày | Năm đào tạo |
|---|---|---|---|---|
| Lập trình viên | Văn phòng | 01/01/2023 | 31/12/2023 | 2023 |
| Thiết kế đồ họa | Remote | 01/02/2023 | 01/02/2024 | 2023 |
| Quản trị hệ thống | Văn phòng | 01/03/2023 | 01/03/2024 | 2023 |

Phép tính kiểm tra:
01/01/2023 + 01/02/2023 = 0 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Công việc lấy từ đâu?
Lấy từ trường Tên công việc trên phiếu ứng tuyển. Nguồn: Tên công việc. Xem mục 7.

#### Cột Nơi làm việc lấy từ đâu?
Lấy giá trị từ trường Mô tả của dòng ứng tuyển. Nguồn: Mô tả. Xem mục 7.

#### Cột Từ ngày lấy từ đâu?
Lấy giá trị từ trường Ngày bắt đầu của dòng. Nguồn: Ngày bắt đầu. Xem mục 7.

#### Cột Đến ngày lấy từ đâu?
Lấy giá trị từ trường Ngày kết thúc của phiếu ứng tuyển nội bộ. Nguồn: Ngày kết thúc của phiếu ứng tuyển nội bộ. Xem mục 7.

#### Cột Thời gian lấy từ đâu?
Lấy giá trị từ trường Ngày bắt đầu của ứng viên. Nguồn: Ngày bắt đầu của ứng viên. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
