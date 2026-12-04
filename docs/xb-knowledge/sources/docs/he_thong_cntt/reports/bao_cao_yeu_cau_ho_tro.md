---
title: Báo cáo Yêu cầu hỗ trợ
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_helpdesk:report.helpdesk.ticket
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Báo cáo Yêu cầu hỗ trợ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_analysis.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Yêu cầu hỗ trợ được sử dụng để quản lý và phân tích hiệu suất xử lý yêu cầu của bộ phận hỗ trợ kỹ thuật. Nhân viên quản trị và đội ngũ hỗ trợ sử dụng báo cáo này để theo dõi trạng thái xử lý, thời gian phản hồi và khối lượng công việc của từng thành viên. Dữ liệu báo cáo được tổng hợp từ các yêu cầu hỗ trợ trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_analysis | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích và đồ thị. Người dùng có thể xem trực tiếp trên màn hình và xuất ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
* Dữ liệu lấy từ các yêu cầu hỗ trợ (Ticket).
* Các dòng dữ liệu được chọn dựa trên các trường: ID, người thực hiện, nhóm, loại yêu cầu, mức độ ưu tiên, tên yêu cầu, khách hàng, trạng thái, ngày tạo, ngày phân công, ngày đóng, công ty và trạng thái hiển thị trên bảng (Kanban).
* Hệ thống tính toán số lượng yêu cầu đã hoàn thành dựa trên việc có ngày đóng hay không.
* Hệ thống tính toán số lượng yêu cầu chưa hoàn thành dựa trên việc thiếu ngày đóng.
* Hệ thống tính toán số lượng yêu cầu chưa phân công dựa trên việc thiếu người thực hiện.
* Các dòng dữ liệu được nhóm theo ID, người thực hiện, nhóm, loại yêu cầu, mức độ ưu tiên, tên yêu cầu, khách hàng, trạng thái, ngày tạo, ngày phân công, ngày đóng và công ty.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các yêu cầu hỗ trợ với các thông tin chi tiết về trạng thái xử lý và thông tin định danh.

Báo cáo được chia thành các nhóm thông tin sau:
*   Thông tin định danh: Tên yêu cầu, Người thực hiện, Nhóm hỗ trợ, Loại yêu cầu, Mức độ ưu tiên, Đối tác, Trạng thái.
*   Thông tin thời gian: Ngày tạo, Ngày phân công, Ngày đóng.
*   Thông tin trạng thái: Trạng thái hiện tại, Thời gian xử lý, Thời gian giải quyết, Thời gian tồn tại.
*   Số liệu thống kê: Số lượng đã hoàn thành, Số lượng chưa hoàn thành, Số lượng chưa phân công.

Thứ tự sắp xếp mặc định của báo cáo dựa trên các trường thông tin định danh và thời gian.

Dòng tổng nằm ở cuối báo cáo [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tiêu đề | Title | `name` | Tiêu đề của yêu cầu hỗ trợ. | Lấy từ trường Tiêu đề (name). | Tiêu đề của yêu cầu (name) | [Code] |
| Đội hỗ trợ | Helpdesk Team | `team_id` | Đội hỗ trợ quản lý yêu cầu. | Lấy từ trường Đội hỗ trợ (team_id). | Đội hỗ trợ (team_id) | [Code] |
| Người sở hữu | Owner | `user_id` | Người sở hữu yêu cầu. | Lấy từ trường Người sở hữu (user_id). | Người sở hữu (user_id) | [Code] |
| Loại yêu cầu | Ticket Type | `ticket_type_id` | Loại yêu cầu hỗ trợ. | Lấy từ trường Loại yêu cầu (ticket_type_id). | Loại yêu cầu (ticket_type_id) | [Code] |
| Giai đoạn | Stage | `stage_id` | Giai đoạn xử lý của yêu cầu hỗ trợ. | Lấy từ trường Giai đoạn (stage_id). | Giai đoạn của yêu cầu hỗ trợ (stage_id) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý yêu cầu hỗ trợ. | Lấy từ trường Công ty (company_id). | Công ty của yêu cầu hỗ trợ (company_id) | [Code] |
| Người yêu cầu | Partner | `partner_id` | Người yêu cầu hỗ trợ. | Lấy từ trường Người yêu cầu (partner_id). | Người yêu cầu của yêu cầu hỗ trợ (partner_id) | [Code] |
| Độ ưu tiên | Priority | `priority_level` | Mức độ ưu tiên của yêu cầu hỗ trợ. | Lấy từ trường Độ ưu tiên (priority_level). | Độ ưu tiên của yêu cầu hỗ trợ (priority_level) | [Code] |
| Ngày tạo | Create Date | `create_date` | Ngày hệ thống ghi nhận yêu cầu hỗ trợ. | Lấy từ trường Ngày tạo (create_date). | Ngày tạo (create_date) | [Code] |
| Ngày giao | Assign Date | `assign_date` | Ngày yêu cầu được phân công cho nhân viên. | Lấy từ trường Ngày giao (assign_date). | Ngày giao (assign_date) | [Code] |
| Ngày đóng | Close Date | `close_date` | Ngày yêu cầu được xử lý hoàn tất. | Lấy từ trường Ngày đóng (close_date). | Ngày đóng (close_date) | [Code] |
| Thời gian chờ Phân công (giờ) | Assigning Duration (hours) | `assign_duration` | Thời gian từ lúc tạo đến khi được phân công. | Lấy từ trường Thời gian chờ Phân công (giờ) (assign_duration). | Thời gian chờ Phân công (giờ) (assign_duration) | [Code] |
| Thời gian Xử lý (giờ) | Resolving Duration (hours) | `resolved_duration` | Thời gian xử lý yêu cầu hỗ trợ. | Lấy giá trị từ trường resolved_duration. | Thời gian xử lý (resolved_duration) | [Code] |
| Vòng đời của Yêu cầu Hỗ trợ (giờ) | Ticket Life (hours) | `ticket_life` | Thời gian từ lúc tạo đến khi đóng yêu cầu. | Lấy giá trị từ trường ticket_life. | Vòng đời của Yêu cầu hỗ trợ (ticket_life) | [Code] |
| Trạng thái kanban | Kanban State | `state` | Trạng thái hiện tại của yêu cầu trên bảng Kanban. | Lấy giá trị từ trường kanban_state. | Trạng thái kanban (kanban_state) | [Code] |
| Hoàn thành | Done | `done` | Số lượng yêu cầu đã hoàn thành. | Đếm số lượng yêu cầu có close_date khác NULL. | Số lượng hoàn thành (done) | [Code] |
| Chưa hoàn thành | Not Done | `not_done` | Số lượng yêu cầu chưa hoàn thành. | Đếm số lượng bản ghi có trường ngày đóng trống. | Số lượng chưa hoàn thành (close_date) | [Code] |
| Chưa phân công | Not Assign | `not_assign` | Số lượng yêu cầu chưa phân công. | Đếm số lượng bản ghi có trường người dùng trống. | Số lượng chưa phân công (user_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
Truy cập báo cáo tại: Trung tâm Hỗ trợ → Báo cáo → menu.helpdesk_analysis

#### Mô tả báo cáo
Báo cáo cung cấp thông tin tổng quát về các yêu cầu hỗ trợ trong hệ thống. Báo cáo hiển thị các thông tin về tiêu đề, đội hỗ trợ, người sở hữu, loại yêu cầu, giai đoạn xử lý và các mốc thời gian quan trọng như ngày tạo, ngày giao, ngày đóng.

Báo cáo tính toán các chỉ số thời gian bao gồm:
*   Thời gian chờ Phân công (giờ): Thời gian từ lúc tạo đến khi được phân công.
*   Thời gian Xử lý (giờ): Thời gian xử lý yêu cầu hỗ trợ.
*   Vòng đời của Yêu cầu Hỗ trợ (giờ): Tổng thời gian từ lúc tạo đến khi đóng yêu cầu.

Ngoài ra, báo cáo thống kê trạng thái hiện tại của yêu cầu trên bảng Kanban và các con số thống kê về số lượng yêu cầu:
*   Hoàn thành: Số lượng yêu cầu đã có ngày đóng.
*   Chưa hoàn thành: Số lượng yêu cầu chưa có ngày đóng.
*   Chưa phân công: Số lượng yêu cầu chưa có người sở hữu.

#### Bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
*   Đội hỗ trợ: Lọc dữ liệu theo đội quản lý yêu cầu.
*   Loại yêu cầu: Lọc dữ liệu theo loại yêu cầu hỗ trợ.
*   Giai đoạn: Lọc dữ liệu theo giai đoạn xử lý.
*   Công ty: Lọc dữ liệu theo công ty quản lý.

Khi áp dụng bộ lọc, hệ thống sẽ lọc các dòng dữ liệu thỏa mãn điều kiện trước khi thực hiện các phép tính tổng hợp và hiển thị trên báo cáo.

#### So sánh các hình thức xem báo cáo
*   Xem trực tiếp trên màn hình: Hiển thị dữ liệu dạng bảng với đầy đủ các cột thông tin chi tiết.
*   In PDF: Định dạng tối ưu cho việc in ấn, hiển thị các cột chính và các chỉ số tổng hợp.
*   Xuất Excel: Xuất toàn bộ dữ liệu báo cáo ra file Excel để phục vụ việc tính toán và phân tích sâu hơn.

#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo.

| Tiêu đề | Đội hỗ trợ | Người sở hữu | Loại yêu cầu | Giai đoạn | Công ty | Người yêu cầu | Độ ưu tiên | Ngày tạo | Ngày giao | Ngày đóng | Thời gian chờ Phân công (giờ) | Thời gian Xử lý (giờ) | Vòng đời của Yêu cầu Hỗ trợ (giờ) | Trạng thái kanban | Hoàn thành | Chưa hoàn thành | Chưa phân công |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lỗi đăng nhập | IT | admin | Kỹ thuật | Đang xử lý | Công ty A | Nguyễn Văn A | Cao | 2023-01-01 | 2023-01-02 | 2023-01-03 | 24 | 48 | 72 | Đang xử lý | 1 | 0 | 0 |
| Lỗi giao diện | Design | editor | Giao diện | Đã xong | Công ty A | Trần Văn B | Trung bình | 2023-01-05 | 2023-01-05 | 2023-01-06 | 0 | 24 | 48 | Đã xong | 1 | 0 | 0 |
| Lỗi bảo mật | Security | admin | Bảo mật | Chưa xử lý | Công ty B | Lê Văn C | Cao | 2023-01-10 | - | - | 48 | - | - | Chưa xử lý | 0 | 1 | 1 |

Kiểm tra phép tính:
24 + 48 = 72

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_analysis | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Thời gian chờ Phân công (giờ) lấy từ đâu?
Lấy từ trường Thời gian chờ Phân công (giờ) (assign_duration). Nguồn: Thời gian chờ Phân công (giờ). Xem mục 7.

#### Cột Thời gian Xử lý (giờ) lấy từ đâu?
Lấy giá trị từ trường resolved_duration. Nguồn: Thời gian xử lý. Xem mục 7.

#### Cột Vòng đời của Yêu cầu Hỗ trợ (giờ) lấy từ đâu?
Lấy giá trị từ trường ticket_life. Nguồn: Vòng đời của Yêu cầu hỗ trợ. Xem mục 7.

#### Cột Hoàn thành lấy từ đâu?
Đếm số lượng yêu cầu có close_date khác NULL. Nguồn: Số lượng hoàn thành (done). Xem mục 7.

#### Cột Chưa hoàn thành lấy từ đâu?
Đếm số lượng bản ghi có trường ngày đóng trống. Nguồn: Số lượng chưa hoàn thành. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng và số dư?
Báo cáo không có dòng tổng riêng và không có số dư đầu kỳ hoặc cuối kỳ. Người dùng sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
