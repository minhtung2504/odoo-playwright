---
title: asset.modify
linh_vuc: Kế toán – Tài sản cố định
loai: wizard
model: asset.modify
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# asset.modify

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này không có trường trạng thái.
- [Ai thao tác](#phân-quyền): chưa xác định [?]
- [Quy trình](#quy-trình): Người dùng chọn bản ghi cần chỉnh sửa và nhấn nút Modify để hệ thống cập nhật thông tin.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Modify cập nhật số kỳ khấu hao và phân bổ báo cáo quản trị.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi số kỳ khấu hao mới nhỏ hơn số lượng dòng đã ghi sổ.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### asset.modify: Chỉnh sửa tài sản: Nút Modify có tác dụng gì?
Cách hỏi khác: Chức năng của nút Modify; bấm nút Modify để làm gì
Nút Modify dùng để cập nhật thông tin chỉnh sửa cho chứng từ. Hệ thống thực hiện thay đổi dựa trên dữ liệu nhập vào và cập nhật các trường tương ứng. Xem mục Nút bấm và chức năng.

#### asset.modify: Chỉnh sửa tài sản: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các trường tự động điền khi tạo mới; thông tin mặc định khi tạo mới
Hệ thống tự điền các trường Option (mặc định là Change Duration), Asset Method Time, Ngày kết thúc, Số lần khấu hao, Số tháng và Reason. Xem mục Giá trị tự động điền.

#### asset.modify: Chỉnh sửa tài sản: Khi chọn thay đổi thời hạn, hệ thống xử lý như thế nào?
Cách hỏi khác: Quy trình thay đổi thời hạn; hệ thống làm gì khi chọn Change Duration
Hệ thống lấy giá trị cũ của Số kỳ khấu hao, Thời kỳ khấu hao và Ngày kết thúc khấu hao để kiểm tra. Nếu hợp lệ, hệ thống cập nhật giá trị mới, tính toán lại bảng khấu hao và ghi lại lịch sử thay đổi vào nhật ký. Hệ thống gửi thông báo "Depreciation board modified" vào nhật ký với nội dung là tên của tài sản. Xem mục Nút bấm và chức năng.

#### asset.modify: Chỉnh sửa tài sản: Hệ thống xử lý thế nào khi thay đổi phân bổ báo cáo quản trị?
Cách hỏi khác: Thay đổi phân bổ báo cáo quản trị; quy trình cập nhật phân bổ
Hệ thống tìm các dòng khấu hao đang ở trạng thái dự thảo và cập nhật phân bổ báo cáo quản trị nếu phân bổ khớp với phân bổ hiện tại của tài sản. Hệ thống cập nhật phân bổ báo cáo quản trị mới cho tài sản và gửi thông báo "Analytic Distribution Modified" vào nhật ký. Xem mục Nút bấm và chức năng.

#### asset.modify: Chỉnh sửa tài sản: Có thể sửa hoặc xóa trường Asset Method Time không?
Cách hỏi khác: Có sửa được Asset Method Time không; xóa Asset Method Time
Không thể chỉnh sửa trường Asset Method Time vì trường này tự tính hoặc tự lấy. Xem mục Sửa và xóa theo trạng thái.

#### asset.modify: Các trường nào tự động điền khi tạo mới tài sản?
Cách hỏi khác: Các trường mặc định khi tạo mới?; Trường nào tự động lấy giá trị khi tạo mới?
Các trường tự điền lúc tạo mới gồm Option (mặc định Change Duration), Asset Method Time, Ngày kết thúc, Số lần khấu hao, Số tháng và Reason. Xem mục Giá trị tự động điền.

#### asset.modify: Ai có quyền thực hiện thao tác Thay đổi thời hạn khấu hao trên tài sản?
Cách hỏi khác: Ai được phép bấm nút Thay đổi?; Quyền thực hiện Thay đổi thời hạn khấu hao thuộc về ai?
Vai trò Quản lý tài sản có quyền Đọc, Ghi, Tạo và Xóa đối với tài sản. Các quyền khác của vai trò này chưa xác định [?]. Xem mục Phân quyền.

#### asset.modify: Hệ thống xử lý thế nào khi chọn thay đổi phân bổ báo cáo quản trị?
Cách hỏi khác: Thay đổi phân bổ báo cáo quản trị xử lý ra sao?; Quy trình thay đổi phân bổ báo cáo quản trị?
Hệ thống lấy danh sách tài khoản báo cáo quản trị hiện tại, tìm các dòng khấu hao đang ở trạng thái dự thảo và cập nhật phân bổ báo cáo quản trị cho các dòng này nếu phân bổ khớp với phân bổ hiện tại của tài sản. Hệ thống cập nhật phân bổ báo cáo quản trị mới cho tài sản và gửi thông báo "Analytic Distribution Modified" vào nhật ký. Xem mục Thay đổi thời hạn khấu hao.

#### asset.modify: Việc thay đổi thời hạn khấu hao có tác động gì đến dữ liệu khác không?
Cách hỏi khác: Thay đổi thời hạn khấu hao ảnh hưởng gì?; Cập nhật thời hạn khấu hao có tác động phụ không?
Hệ thống cập nhật Số kỳ khấu hao, Thời kỳ khấu hao và Ngày kết thúc khấu hao mới, tính toán lại bảng khấu hao và ghi lại lịch sử thay đổi vào nhật ký. Hệ thống gửi thông báo "Depreciation board modified" vào nhật ký với nội dung là tên của tài sản. Xem mục Thay đổi thời hạn khấu hao.

#### asset.modify: Khi bấm nút Thay đổi thời hạn khấu hao, hệ thống có sinh ra chứng từ hay bút toán nào không?
Cách hỏi khác: Thay đổi thời hạn khấu hao có tạo chứng từ không?; Có sinh ra bút toán nào khi Thay đổi thời hạn khấu hao không?
Hệ thống cập nhật các trường tương ứng và không sinh chứng từ. Bút toán Nợ/Có được thực hiện theo trường cấu hình. Xem mục Thay đổi thời hạn khấu hao.

## Cấu hình trước khi dùng

Mở chứng từ tại menu: không có.
Danh mục cần khai báo trước: không có.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình thực hiện
1. Người dùng chọn bản ghi cần chỉnh sửa.
2. Nhấn nút Modify.
3. Hệ thống thực hiện thay đổi dựa trên dữ liệu nhập vào.

Các bước chính của chức năng:
- Chỉnh sửa thông tin: Người dùng thực hiện thay đổi các thông tin trên bản ghi thông qua nút Modify.
- Cập nhật dữ liệu: Hệ thống ghi nhận các thay đổi sau khi nhấn nút Modify.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Modify
1. Chọn chứng từ cần chỉnh sửa.
2. Nhấn nút Modify.
3. Nhập thông tin vào các trường bắt buộc: Reason, Số lần khấu hao, và Option.
4. Lưu thay đổi.

Kết quả: Hệ thống cập nhật thông tin chỉnh sửa cho chứng từ.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Thay đổi thời hạn khấu hao
Người dùng thực hiện thay đổi thời hạn khấu hao của tài sản khi số kỳ khấu hao mới vẫn đảm bảo điều kiện hệ thống.

1. Người dùng chọn bản ghi tài sản cần chỉnh sửa.
2. Nhấn nút Modify.
3. Chọn tùy chọn thay đổi thời hạn.
4. Nhập Số kỳ khấu hao mới (ví dụ: 120 kỳ - số liệu minh họa).
5. Hệ thống kiểm tra nếu Số kỳ khấu hao mới nhỏ hơn số lượng dòng khấu hao đã được ghi sổ thì báo lỗi "Adjusted number of depreciation cant be smaller than number of depreciation linked to journal entry".
6. Hệ thống cập nhật Số kỳ khấu hao, Thời kỳ khấu hao và Ngày kết thúc khấu hao mới.
7. Hệ thống tính toán lại bảng khấu hao.
8. Hệ thống ghi lại lịch sử thay đổi của các trường Số kỳ khấu hao, Thời kỳ khấu hao và Ngày kết thúc khấu hao vào nhật ký.
9. Hệ thống gửi thông báo "Depreciation board modified" vào nhật ký với nội dung là tên của tài sản.

Kết quả:
- Cập nhật các trường tương ứng trên tài sản.
- Không sinh chứng từ.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Thay đổi phân bổ báo cáo quản trị
Người dùng thực hiện cập nhật phân bổ báo cáo quản trị khi phân bổ mới khác với phân bổ hiện tại.

1. Người dùng chọn bản ghi tài sản cần chỉnh sửa.
2. Nhấn nút Modify.
3. Chọn tùy chọn thay đổi phân bổ báo cáo quản trị.
4. Hệ thống lấy danh sách tài khoản báo cáo quản trị hiện tại.
5. Hệ thống tìm các dòng khấu hao đang ở trạng thái dự thảo.
6. Hệ thống cập nhật phân bổ báo cáo quản trị cho các dòng khấu hao này nếu phân bổ khớp với phân bổ hiện tại của tài sản.
7. Hệ thống cập nhật phân bổ báo cáo quản trị mới cho tài sản.
8. Hệ thống lấy danh sách tài khoản báo cáo quản trị mới.
9. Hệ thống gửi thông báo "Analytic Distribution Modified" vào nhật ký với nội dung mô tả sự thay đổi từ danh sách cũ sang danh sách mới.

Kết quả:
- Cập nhật các trường tương ứng trên tài sản.
- Không sinh chứng từ.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Reason | Reason | Lý do | Tùy chỉnh Xboss |
| Số lần khấu hao | Number of Depreciations | - | Tùy chỉnh Xboss |
| Số tháng | Period Length | - | Tùy chỉnh Xboss |
| Ngày kết thúc | Ending date | - | Tùy chỉnh Xboss |
| Asset Method Time | Asset Method Time | - | Tùy chỉnh Xboss |
| Option | Option | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Reason | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Luôn sửa được |
| Số lần khấu hao | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Luôn sửa được |
| Số tháng | Người dùng nhập | tự điền lúc tạo mới | - | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | tự điền lúc tạo mới | - | Luôn sửa được |
| Asset Method Time | Tự tính | tự điền lúc tạo mới; tự tính | - | Không sửa tay (tự tính hoặc tự lấy) |
| Option | Người dùng nhập | mặc định Change Duration | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Option:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Change Duration | Thay đổi thời hạn |
| Change Analytic Distribution | Thay đổi phân bổ phân tích |

## Giá trị tự động điền

Lúc tạo mới:
- Option: mặc định Change Duration
- Asset Method Time: tự điền lúc tạo mới; tự tính
- Ngày kết thúc: tự điền lúc tạo mới
- Số lần khấu hao: tự điền lúc tạo mới
- Số tháng: tự điền lúc tạo mới
- Reason: tự điền lúc tạo mới

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Modify | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Modify
- Kích hoạt: nút Modify trên tài sản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Kiểm tra nếu tùy chọn là thay đổi thời hạn:
     - Lấy giá trị cũ của Số kỳ khấu hao, Thời kỳ khấu hao và Ngày kết thúc khấu hao.
     - Kiểm tra nếu Số kỳ khấu hao mới nhỏ hơn số lượng dòng khấu hao đã được ghi sổ. Nếu vi phạm, hệ thống báo "Adjusted number of depreciation cant be smaller than number of depreciation linked to journal entry"
     - Cập nhật Số kỳ khấu hao, Thời kỳ khấu hao và Ngày kết thúc khấu hao mới.
     - Tính toán lại bảng khấu hao.
     - Ghi lại lịch sử thay đổi của các trường Số kỳ khấu hao, Thời kỳ khấu hao và Ngày kết thúc khấu hao vào nhật ký.
     - Gửi thông báo "Depreciation board modified" vào nhật ký với nội dung là tên của tài sản.
  2. Kiểm tra nếu tùy chọn là thay đổi phân bổ báo cáo quản trị và phân bổ mới khác với phân bổ hiện tại:
     - Lấy danh sách tài khoản báo cáo quản trị hiện tại.
     - Tìm các dòng khấu hàng đang ở trạng thái dự thảo.
     - Cập nhật phân bổ báo cáo quản trị cho các dòng khấu hao này nếu phân bổ khớp với phân bổ hiện tại của tài sản.
     - Cập nhật phân bổ báo cáo quản trị mới cho tài sản.
     - Lấy danh sách tài khoản báo cáo quản trị mới.
     - Gửi thông báo "Analytic Distribution Modified" vào nhật ký với nội dung mô tả sự thay đổi từ danh sách cũ sang danh sách mới.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: cập nhật các trường tương ứng; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Modify | "Adjusted number of depreciation cant be smaller than number of depreciation linked to journal entry" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Asset Method Time | Không sửa tay (tự tính hoặc tự lấy) | Không |
| - | - | - |

Chi tiết điều kiện:
- Không có dữ kiện về việc thêm hoặc xóa chứng từ khi nào. [?]
- Không có dữ kiện về trạng thái cho phép xóa chứng từ. [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| asset manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty. Hiện tại, mẫu dữ liệu này không có trường công ty và chưa có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo vận hành hệ thống.

Vai trò Quản lý tài sản có quyền Đọc, Ghi, Tạo và Xóa đối với tài sản. Các quyền khác của vai trò này chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/asset_modify.md](../../_tech/ke_toan_tai_chinh/asset_modify.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
