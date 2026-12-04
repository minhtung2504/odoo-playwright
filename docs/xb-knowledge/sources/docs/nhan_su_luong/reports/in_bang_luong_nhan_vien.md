---
title: In bảng lương nhân viên
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_payslip_report:hr.payroll.report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# In bảng lương nhân viên

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Lương → Báo cáo → In bảng lương nhân viên.
- Ai mở được: theo quyền xem mục cha.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để tổng hợp và in bảng lương nhân viên theo các tiêu chí khác nhau như phòng ban, loại hình chi trả hoặc theo mẫu quy định của pháp luật. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để kiểm tra dữ liệu lương trước khi chi trả. Dữ liệu được trích xuất từ các chứng từ lương và các loại khoản lương đã được định nghĩa trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → In bảng lương nhân viên | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print | Không kiểm tra | Hệ thống hỗ trợ nhiều mẫu báo cáo khác nhau tùy thuộc vào cấu hình và loại báo cáo cần xuất: |
| | | | - Bảng lương tổng hợp theo phòng ban |
| | | | - Bảng lương nhân viên |
| | | | - Bảng lương nhân viên qua ngân hàng |
| | | | - Bảng lương nhân viên qua ngân hàng không có phòng ban |
| | | | - Bảng tổng hợp lương (HRR4) |
| | | | - Bảng chi lương qua ngân hàng (HRR4) |
| | | | - Bảng tính chi tiết thuế thu nhập cá nhân (HRR4) |
| | | | - Bảng danh sách chi phí công đoàn (HRR4) |
| | | | - Bảng danh sách nộp bảo hiểm xã hội (HRR4) |
| | | | - Bảng lương tổng hợp theo phòng ban (Account) |
| | | | - Các mẫu báo cáo trên đều được xuất dưới dạng PDF thông qua trình duyệt. |
| | | | - Không có tùy chọn Xuất Excel hoặc Xem trực tiếp trên màn hình. |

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
*   Chọn Phòng ban và Bao gồm phòng ban cấp dưới: Nếu chọn một phòng ban cụ thể nhưng không bật tùy chọn Bao gồm phòng ban cấp dưới, hệ thống chỉ hiển thị dữ liệu của đúng phòng ban đó. Để xem toàn bộ dữ liệu của phòng ban và các đơn vị trực thuộc, cần đảm bảo tùy chọn Bao gồm phòng ban cấp dưới được bật.
*   Từ ngày và Đến ngày: Khi chọn khoảng thời gian, hệ thống lọc các dòng phát sinh trong khoảng ngày này. Nếu không chọn ngày, hệ thống có thể hiển thị toàn bộ dữ liệu hoặc dữ liệu mặc định tùy theo cấu hình. Cần kiểm tra kỹ để tránh bỏ sót dữ liệu hoặc lấy dư dữ liệu ngoài kỳ báo cáo.
*   Lọc trạng thái: Mặc định hệ thống hiển thị tất cả trạng thái. Nếu chỉ muốn xem các phiếu lương đã hoàn thành hoặc đang chờ duyệt, cần chọn đúng trạng thái mong muốn trong bộ lọc để tránh nhầm lẫn với các phiếu lương đang ở trạng thái khác.
*   Phương thức thanh toán và Ngân hàng: Khi chọn phương thức thanh toán hoặc ngân hàng cụ thể, hệ thống sẽ lọc các dòng có dữ liệu tương ứng. Nếu chọn nhưng không thấy dữ liệu, cần kiểm tra xem dữ liệu thực tế có được nhập vào các trường này hay không.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ các chứng từ lương và các bút toán liên quan đến chi phí lương.
*   Hệ thống lọc các dòng dựa trên Công ty, Khoảng ngày và Loại tài khoản.
*   Các dòng thuộc các loại tài khoản không thuộc phạm vi báo cáo lương sẽ bị loại bỏ.
*   Dữ liệu được tổng hợp theo đơn vị hoặc phòng ban tùy thuộc vào loại báo cáo được chọn.
*   Các dòng có trạng thái không hợp lệ hoặc không thuộc kỳ lương hiện tại sẽ bị loại bỏ [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị thông tin tổng hợp lương nhân viên theo các tiêu chí lựa chọn. Nội dung báo cáo được chia thành các khối dữ liệu dựa trên cấu trúc của các mẫu báo cáo (Template) được định nghĩa trong hệ thống.

Báo cáo hiển thị các thông tin sau:
*   Thông tin chung: Các thông tin định danh về kỳ báo cáo, đơn vị hoặc phòng ban.
*   Chi tiết lương: Các dòng dữ liệu phát sinh lương, phụ cấp và các khoản trích trừ.
*   Tổng hợp: Các dòng tổng cộng theo nhóm hoặc theo phòng ban tùy thuộc vào mẫu báo cáo được chọn.

Thứ tự sắp xếp mặc định của báo cáo dựa trên các trường dữ liệu của nhân viên và kết quả tính toán lương. Các dòng tổng nằm ở cuối mỗi nhóm dữ liệu hoặc cuối báo cáo để tổng hợp toàn bộ giá trị.

Lưu ý:
> **Quan trọng:** Hệ thống hỗ trợ nhiều mẫu báo cáo khác nhau (như báo cáo tổng hợp theo phòng ban, báo cáo chi tiết qua ngân hàng, báo cáo tổng hợp lương HRR4...). Cấu trúc hiển thị và thứ tự sắp xếp sẽ thay đổi tùy thuộc vào mẫu báo cáo được chọn khi thực hiện lệnh In.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → In bảng lương nhân viên | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dữ liệu của các đơn vị trực thuộc phòng ban?
Do tùy chọn Bao gồm phòng ban cấp dưới chưa được bật. Cần đảm bảo tùy chọn này được bật để xem toàn bộ dữ liệu của phòng ban và các đơn vị trực thuộc.

#### Vì sao báo cáo hiển thị quá nhiều dữ liệu ngoài kỳ báo cáo?
Do không chọn hoặc chọn sai khoảng thời gian trong trường Từ ngày và Đến ngày. Cần kiểm tra kỹ để tránh bỏ sót hoặc lấy dư dữ liệu.

#### Vì sao báo cáo thiếu dòng khi chọn Phương thức thanh toán hoặc Ngân hàng?
Vì hệ thống lọc các dòng có dữ liệu tương ứng với lựa chọn của người dùng. Cần kiểm tra xem dữ liệu thực tế có được nhập vào các trường này hay không.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
