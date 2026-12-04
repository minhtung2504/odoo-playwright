---
title: Lịch sử truy cập yêu cầu chữ ký
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: sign.log
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Lịch sử truy cập yêu cầu chữ ký

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Lịch sử truy cập yêu cầu chữ ký
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Tạo mới tự động cập nhật thông tin yêu cầu chữ ký và tính toán mã băm
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo Log history of sign requests cannot be deleted khi lưu
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Lịch sử truy cập yêu cầu chữ ký: Tại sao không thể sửa nội dung khi trạng thái là Sau ký tên?
Cách hỏi khác: -
Tại sao không sửa được khi đã ký; Chỉnh sửa trạng thái Sau ký tên
Hệ thống không cho phép sửa tay khi chứng từ ở trạng thái Sau ký tên. Chứng từ chỉ cho phép sửa ở trạng thái Trước khi ký tên.
Xem mục Sửa và xóa theo trạng thái.

#### Lịch sử truy cập yêu cầu chữ ký: Tại sao không thể sửa trường Hash?
Cách hỏi khác: -
Tại sao không sửa được mã băm; Chỉnh sửa trường Hash
Hệ thống không cho phép thay đổi Hash ở mọi trạng thái.
Xem mục Sửa và xóa theo trạng thái.

#### Khi tạo mới lịch sử truy cập yêu cầu chữ ký, hệ thống tự động lấy dữ liệu gì?
Cách hỏi khác: -
Tạo mới tự động lấy gì; Dữ liệu tự động điền khi tạo mới
Hệ thống tự động lấy ID yêu cầu truy cập chữ ký, ID yêu cầu chữ ký, trạng thái yêu cầu, vĩ độ, kinh độ, ID đối tác, người dùng, địa chỉ IP và thời điểm truy cập. Ngày ghi nhật ký mặc định là thời gian hiện tại.
Xem mục Giá trị tự động điền.

#### Lịch sử truy cập yêu cầu chữ ký: Hệ thống xử lý thế nào khi nhấn nút Lưu?
Cách hỏi khác: -
Bấm nút Lưu thì sao; Lưu thay đổi
Hệ thống ngăn chặn việc chỉnh sửa dữ liệu.
Xem mục Lưu thay đổi.

#### Lịch sử truy cập yêu cầu chữ ký: Tại sao không thể xóa chứng từ ở trạng thái Đã chia sẻ?
Cách hỏi khác: -
Tại sao không xóa được khi Đã chia sẻ; Xóa chứng từ trạng thái Đã chia sẻ
Chứng từ chỉ có thể xóa ở trạng thái Đã huỷ.
Xem mục Sửa và xóa theo trạng thái.

#### Lịch sử truy cập yêu cầu chữ ký: Hệ thống tính toán mã băm (hash) như thế nào khi tạo mới?
Cách hỏi khác: -
Cách tính mã băm khi tạo mới; Mã băm tính thế nào
Hệ thống lấy dữ liệu từ tệp đính kèm của mẫu chữ ký để tính toán nếu không có hoạt động trước đó. Mã băm mới được tạo bằng cách kết hợp mã băm cũ (nếu có) với nội dung dữ liệu hiện tại.
Xem mục Tạo mới.

#### Lịch sử truy cập yêu cầu chữ ký: Địa chỉ IP của khách truy cập được lấy từ đâu?
Cách hỏi khác: Địa chỉ IP của khách truy cập tự động điền từ đâu?; Địa chỉ IP của khách truy cập lấy từ đâu?
Hệ thống tự động lấy từ yêu cầu hiện tại và gán thêm khi lưu mới.
Xem mục Giá trị tự động điền.

#### Lịch sử truy cập yêu cầu chữ ký: Người dùng được tự động điền từ đâu?
Cách hỏi khác: Người dùng tự động điền từ đâu?; Người dùng lấy từ đâu?
Hệ thống tự động lấy từ người dùng hiện tại và gán thêm khi lưu mới.
Xem mục Giá trị tự động điền.

#### Lịch sử truy cập yêu cầu chữ ký: Trường Không thể thay đổi Hash được tự động điền như thế nào?
Cách hỏi khác: Trường Không thể thay đổi Hash lấy từ đâu?; Không thể thay đổi Hash tự động điền từ đâu?
Hệ thống gán thêm giá trị khi lưu mới.
Xem mục Giá trị tự động điền.

#### Ai có quyền xem lịch sử truy cập yêu cầu chữ ký?
Cách hỏi khác: Ai được xem nhật ký ký?; Ai có quyền xem bản ghi nhật ký ký?
Người dùng thuộc Nhóm người dùng ký chỉ được xem các bản ghi nhật ký ký có liên quan đến đối tác của họ hoặc do chính họ tạo ra. Người dùng thuộc Nhóm quản lý ký có quyền xem toàn bộ bản ghi nhật ký ký.
Xem mục Phân quyền.

#### Lịch sử truy cập yêu cầu chữ ký: Hệ thống tính toán mã băm (hash) như thế nào?
Cách hỏi khác: Cách tính mã băm là gì?; Mã băm được tính toán thế nào?
Hệ thống tính toán mã băm dựa trên hành động và nội dung tệp đính kèm của mẫu chữ ký. Nếu hành động là tạo mới hoặc ký, hệ thống tìm kiếm hoạt động gần nhất của cùng một yêu cầu chữ ký để lấy mã băm cũ; nếu không có hoạt động trước đó, hệ thống lấy dữ liệu từ tệp đính kèm của mẫu chữ ký để tính toán. Mã băm mới được tạo bằng cách kết hợp mã băm cũ (nếu có) với nội dung dữ liệu hiện tại.
Xem mục Tạo mới.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Truy cập vào menu Kế toán ‣ Cấu hình ‣ Thiết lập để thực hiện cấu hình.

Các danh mục cần khai báo trước bao gồm:
*   Yêu cầu ký tên
*   Mục yêu cầu chữ ký
*   Người dùng
*   Liên hệ

Không có thông tin về tham số cần bật hoặc cách cấp số chứng từ.

## Quy trình

Đã chia sẻ -> Trước khi ký tên -> Sau khi ký tên -> Chữ ký bị từ chối / Đã huỷ / Đã hết hạn

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Đã chia sẻ | Trước khi ký tên | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Trước khi ký tên | Sau khi ký tên | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Trước khi ký tên | Chữ ký bị từ chối | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Trước khi ký tên | Đã huỷ | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Trước khi ký tên | Đã hết hạn | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

1. Chọn mục Lịch sử truy cập yêu cầu chữ ký.
2. Nhập các thông tin sau:
   - Ngày ghi nhật ký
   - Địa chỉ IP của khách truy cập
   - Hành động đã thực hiện
   - Trạng thái yêu cầu trên nhật ký hoạt động
3. Nhấn nút Lưu.

Kết quả: Hệ thống ghi nhận lịch sử truy cập yêu cầu chữ ký mới.

> **Lưu ý:** Các trường Ngày ghi nhật ký, Địa chỉ IP của khách truy cập, Hành động đã thực hiện và Trạng thái yêu cầu trên nhật ký hoạt động là bắt buộc.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới lịch sử truy cập yêu cầu chữ ký

Người dùng thực hiện hành động tạo mới cho yêu cầu chữ ký. Hệ thống tự động thực hiện các bước sau:

1. Hệ thống xác định các giá trị cần thiết từ yêu cầu truy cập chữ ký và các mục yêu cầu chữ ký liên quan.
2. Hệ thống cập nhật các thông tin:
   - ID yêu cầu truy cập chữ ký.
   - ID yêu cầu chữ ký.
   - Trạng thái yêu cầu.
   - Vĩ độ và Kinh độ (lấy từ vị trí địa lý của yêu cầu nếu trạng thái không phải là "Trước khi ký tên", nếu không có dữ liệu thì mặc định là 0.0).
   - ID đối tác (lấy từ yêu cầu truy cập chữ ký hoặc từ người dùng hiện tại).
3. Hệ thống xác định người dùng thực hiện và địa chỉ IP của yêu cầu.
4. Hệ thống ghi nhận thời điểm truy cập.
5. Hệ thống tính toán mã băm (hash) dựa trên hành động và nội dung tệp đính kèm của mẫu chữ ký:
   - Nếu hành động là "tạo mới" hoặc "ký", hệ thống tìm kiếm hoạt động gần nhất của cùng một yêu cầu chữ ký để lấy mã băm cũ.
   - Nếu không có hoạt động trước đó, hệ thống lấy dữ liệu từ tệp đính kèm của mẫu chữ ký để tính toán.
   - Mã băm mới được tạo bằng cách kết hợp mã băm cũ (nếu có) với nội dung dữ liệu hiện tại.
6. Hệ thống lưu thông tin vào lịch sử truy cập yêu cầu chữ ký.

Kết quả:
- Hệ thống sinh chứng từ Lịch sử truy cập yêu cầu chữ ký ở trạng thái Đã chia sẻ.
- Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- ID yêu cầu truy cập chữ ký: 1001
- ID yêu cầu chữ ký: 5001
- Trạng thái yêu cầu: Đã chia sẻ
- Vĩ độ: 10.7626
- Kinh độ: 106.6602
- ID đối tác: 200
- Người dùng: Nguyễn Văn A
- Địa chỉ IP: 192.168.1.1
- Thời điểm truy cập: 08:00:00 ngày 01/01/2024

> **Lưu ý:** Hệ thống chỉ lấy vĩ độ và kinh độ nếu trạng thái yêu cầu không phải là "Trước khi ký tên". Nếu không có dữ liệu vị trí, hệ thống mặc định giá trị là 0.0.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Ngày ghi nhật ký | Log Date | Lưu ngày giờ thực hiện hành động. | Tùy chỉnh Xboss |
| Yêu cầu ký tên | Sign Request Id | Liên kết với yêu cầu ký tên. | Tùy chỉnh Xboss |
| Mục yêu cầu chữ ký | Sign Request Item Id | Liên kết với mục yêu cầu chữ ký. | Tùy chỉnh Xboss |
| Người dùng | User Id | Xác định người dùng thực hiện hành động. | Tùy chỉnh Xboss |
| Liên hệ | Partner Id | Nhận diện liên hệ liên quan. | Tùy chỉnh Xboss |
| Vĩ độ | Latitude | Lưu tọa độ vĩ độ. | Tùy chỉnh Xboss |
| Kinh độ | Longitude | Lưu tọa độ kinh độ. | Tùy chỉnh Xboss |
| Địa chỉ IP của khách truy cập | IP address of the visitor | Ghi lại địa chỉ IP của khách truy cập. | Tùy chỉnh Xboss |
| Không thể thay đổi Hash | Inalterability Hash | - | Tùy chỉnh Xboss |
| User token | User token | - | Tùy chỉnh Xboss |
| Hành động đã thực hiện | Action Performed | Ghi lại hành động đã thực hiện. | Tùy chỉnh Xboss |
| Trạng thái yêu cầu trên nhật ký hoạt động | State of the request on action log | Theo dõi trạng thái yêu cầu trên nhật ký hoạt động. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Ngày ghi nhật ký | Người dùng nhập | mặc định fields.Datetime.now; gán thêm khi lưu mới | Luôn bắt buộc | Luôn sửa được |
| Yêu cầu ký tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mục yêu cầu chữ ký | Người dùng nhập | - | - | Luôn sửa được |
| Người dùng | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Liên hệ | Người dùng nhập | - | - | Luôn sửa được |
| Vĩ độ | Người dùng nhập | - | - | Luôn sửa được |
| Kinh độ | Người dùng nhập | - | - | Luôn sửa được |
| Địa chỉ IP của khách truy cập | Người dùng nhập | gán thêm khi lưu mới | Luôn bắt buộc | Luôn sửa được |
| Không thể thay đổi Hash | Hệ thống điền | gán thêm khi lưu mới | - | Không sửa tay |
| User token | Người dùng nhập | - | - | Luôn sửa được |
| Hành động đã thực hiện | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Trạng thái yêu cầu trên nhật ký hoạt động | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Hành động đã thực hiện:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tạo | Tạo mới chứng từ |
| Xem/Tải xuống | Xem hoặc tải chứng từ |
| Lưu | Lưu chứng từ |
| Chữ ký | Nhập chữ ký |
| Từ chối | Từập chứng từ |
| Hủy | Hủy bỏ chứng từ |
| Cập nhật email | Cập nhật thông tin email |
| Cập nhật | Cập nhật thông tin chứng từ |

Giá trị của Trạng thái yêu cầu trên nhật ký hoạt động:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đã chia sẻ | - |
| Trước khi ký tên | - |
| Sau khi ký tên | - |
| Chữ ký bị từ chối | - |
| Đã huỷ | - |
| Đã hết hạn | - |

## Giá trị tự động điền

Lúc tạo mới:
- Ngày ghi nhật ký: mặc định fields.Datetime.now; gán thêm khi lưu mới

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Ngày ghi nhật ký (gán thêm khi lưu mới), Địa chỉ IP của khách truy cập (gán thêm khi lưu mới), Không thể thay đổi Hash (gán thêm khi lưu mới), Người dùng (gán thêm khi lưu mới)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống ngăn chặn việc chỉnh sửa dữ liệu.
- Dữ liệu tự lấy: không có
- Kết quả: không có; không có; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Xác định các giá trị cần thiết từ yêu cầu truy cập chữ ký và các mục yêu cầu chữ ký liên quan.
  2. Cập nhật các thông tin bao gồm:
     - ID yêu cầu truy cập chữ ký
     - ID yêu cầu chữ ký
     - Trạng thái yêu cầu
     - Vĩ độ và Kinh độ (lấy từ vị trí địa lý của yêu cầu nếu trạng thái không phải là "Trước khi ký tên", nếu không có dữ liệu thì mặc định là 0.0)
     - ID đối tác (lấy từ yêu cầu truy cập chữ ký hoặc từ người dùng hiện tại)
  3. Xác định người dùng thực hiện và địa chỉ IP của yêu cầu.
  4. Ghi nhận thời điểm truy cập.
  5. Tính toán mã băm (hash) dựa trên hành động và nội dung tệp đính kèm của mẫu chữ ký:
     - Nếu hành động là "tạo mới" hoặc "ký", hệ thống tìm kiếm hoạt động gần nhất của cùng một yêu cầu chữ ký để lấy mã băm cũ.
     - Nếu không có hoạt động trước đó, hệ thống lấy dữ liệu từ tệp đính kèm của mẫu chữ ký để tính toán.
     - Mã băm mới được tạo bằng cách kết hợp mã băm cũ (nếu có) với nội dung dữ liệu hiện tại.
  6. Lưu thông tin vào lịch sử truy cập yêu cầu chữ ký.
- Dữ liệu tự lấy:
  - ID yêu cầu truy cập chữ ký lấy từ mục yêu cầu chữ ký
  - ID yêu cầu chữ ký lấy từ yêu cầu chữ ký
  - Trạng thái yêu cầu lấy từ yêu cầu chữ ký
  - Vĩ độ lấy từ vị trí địa lý của yêu cầu (nếu trạng thái không phải là "Trước khi ký tên")
  - Kinh độ lấy từ vị trí địa lý của yêu cầu (nếu trạng thái không phải là "Trước khi ký tên")
  - ID đối tác lấy từ mục yêu cầu chữ ký hoặc từ người dùng hiện tại
  - Người dùng lấy từ người dùng hiện tại
  - Địa chỉ IP lấy từ yêu cầu hiện tại
  - Thời điểm truy cập lấy từ thời gian hiện tại
- Kết quả: sinh chứng từ Lịch sử truy cập yêu cầu chữ ký ở trạng thái Đã chia sẻ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "Log history of sign requests cannot be deleted!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trước khi ký tên | Sau khi ký tên | Chữ ký bị từ chối | Đã huỷ | Đã hết hạn | Đã chia sẻ |
| - | Sửa được | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |

Không thể thay đổi Hash không thể sửa tay ở mọi trạng thái.

Chứng từ chỉ có thể xóa ở trạng thái Đã huỷ.

> **Lưu ý:** Việc thêm hoặc xóa chứng từ chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| sign user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhóm người dùng ký chỉ được xem các bản ghi nhật ký ký có liên quan đến đối tác của họ hoặc do chính họ tạo ra. Người dùng thuộc Nhóm quản lý ký có quyền xem toàn bộ bản ghi nhật ký ký.

Quy tắc lọc áp dụng cho nhóm cụ thể và yêu cầu thỏa mãn đồng thời các điều kiện trong cùng một quy tắc. Hệ thống hỗ trợ đa công ty vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Các trường, nút và menu sẽ được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực hiện vượt phân quyền để đảm bảo vận hành hệ thống.

Vai trò của Nhóm người dùng ký là xem nhật ký ký [?]. Vai trò của Nhóm quản lý ký là xem nhật ký ký [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-201 | Hệ thống sử dụng quyền hệ thống để truy vấn dữ liệu lịch sử hoạt động của yêu cầu ký trước khi tính toán mã băm cho nội dung ký. | Việc sử dụng quyền hệ thống đảm bảo hệ thống có thể truy cập được các bản ghi lịch sử hoạt động trước đó để so sánh và tạo mã băm. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_log.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là logic nghiệp vụ cần thiết để xác định mã băm của nội dung ký. |
| HT-KT-202 | Trường Mã yêu cầu ký không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu trường này trên giao diện không ảnh hưởng đến tính năng hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_log.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc xử lý logic nghiệp vụ. |
| HT-KT-203 | Trường Mã định danh mục ký yêu cầu không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toàn vẹn của dữ liệu hay quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_log.md#trường) | Giữ nguyên vì trường này không có trên giao diện nhưng vẫn cần thiết cho các xử lý nội bộ. |
| HT-KT-204 | Trường Người dùng không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_log.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/sign_log.md](../../_tech/ke_toan_tai_chinh/sign_log.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
