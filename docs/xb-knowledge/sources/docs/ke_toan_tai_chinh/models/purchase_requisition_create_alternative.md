---
title: Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù
linh_vuc: Mua hàng
loai: wizard
model: purchase.requisition.create.alternative
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới công cụ để thiết lập các giá trị dự trù và nhấn nút Create Alternative để thực hiện các thao tác liên quan đến phương án thay thế.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Create Alternative lấy các giá trị từ đơn mua hàng gốc để tạo đơn mua hàng mới và tính toán lại thuế.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi người dùng bấm nút Create Alternative nếu nhà cung cấp hoặc sản phẩm có cảnh báo chặn.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù: Nút Create Alternative trên đơn mua hàng có tác dụng gì?
Cách hỏi khác: -
Nút Create Alternative làm gì; chức năng của nút Create Alternative
Hệ thống lấy các giá trị từ đơn mua hàng gốc như ngày đặt hàng, nhà cung cấp, người sử dụng, địa chỉ giao hàng và nguồn gốc để tạo đơn mua hàng mới. Hệ thống cũng lấy các dòng sản phẩm và thông tin sổ nhật ký từ đơn mua hàng gốc. Sau đó, hệ thống tự động tính toán lại mã thuế cho các dòng sản phẩm trên đơn mua mới.
Xem mục Nút bấm và chức năng.

#### Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù: Hệ thống tự động lấy những thông tin nào khi tạo đơn mua thay thế?
Cách hỏi khác: -
Thông tin tự động lấy; các trường tự động điền
Hệ thống tự động lấy ngày đặt hàng, nhà cung cấp, người sử dụng, địa chỉ giao hàng và nguồn gốc từ đơn mua hàng gốc. Hệ thống cũng lấy các dòng sản phẩm và thông tin sổ nhật ký từ đơn mua hàng gốc.
Xem mục Nút bấm và chức năng.

#### Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù: Đơn mua hàng mới được tạo từ nút Create Alternative có những thay đổi gì về liên kết?
Cách hỏi khác: -
Thay đổi liên kết đơn mua; liên kết yêu cầu mua hàng
Hệ thống tự động loại bỏ liên kết với yêu cầu mua hàng cũ khi tạo đơn mua thay thế.
Xem mục Liên kết phân hệ khác.

#### Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù: Điều kiện nào để người dùng có quyền thực hiện hành động tạo đơn mua thay thế?
Cách hỏi khác: -
Điều kiện quyền hạn; quyền tạo đơn mua thay thế
Người dùng phải thuộc nhóm có quyền cảnh báo mua hàng. Đơn mua hiện tại không được ở trạng thái bị chặn tạo.
Xem mục Liên kết phân hệ khác.

#### Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù: Hệ thống xử lý thế nào với thuế khi tạo đơn mua thay thế?
Cách hỏi khác: -
Xử lý thuế đơn mua mới; tính toán lại thuế
Hệ thống tự động tính toán lại mã thuế cho các dòng sản phẩm trên đơn mua mới.
Xem mục Liên kết phân hệ khác.

#### Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù: Ai có quyền thực hiện thao tác tạo đơn mua thay thế?
Cách hỏi khác: quyền tạo đơn mua thay thế; ai được bấm nút Create Alternative
Người dùng phải thuộc nhóm có quyền cảnh báo mua hàng. Hệ thống kiểm tra quyền hạn trước khi thực hiện tạo đơn mua thay thế.
Xem mục Create Alternative.

#### Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù: Hệ thống tự động điền thông tin gì khi tạo mới đơn mua thay thế?
Cách hỏi khác: thông tin tự động điền; mặc định khi tạo mới
Hệ thống mặc định thiết lập Sao chép sản phẩm là True.
Xem mục Giá trị tự động điền.

#### Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù: Hệ thống kiểm tra điều kiện gì trước khi cho phép tạo đơn mua thay thế?
Cách hỏi khác: điều kiện tạo đơn mua thay thế; lỗi khi tạo đơn mua thay thế
Đơn mua hiện tại không được ở trạng thái bị chặn tạo. Hệ thống kiểm tra nếu nhà cung cấp hoặc sản phẩm được sao chép có cảnh báo chặn thì sẽ hiển thị thông báo lỗi và không cho phép tạo.
Xem mục Liên kết phân hệ khác.

#### Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù: Hệ thống xử lý thế nào với các dòng sản phẩm trên đơn mua mới?
Cách hỏi khác: tính toán lại thuế; xử lý dòng sản phẩm
Hệ thống tự động tính toán lại mã thuế cho các dòng sản phẩm trên đơn mua mới.
Xem mục Liên kết phân hệ khác.

#### Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù: Các thông tin nào được lấy từ đơn mua hàng gốc để tạo đơn mua mới?
Cách hỏi khác: dữ liệu lấy từ đơn gốc; thông tin đơn mua mới
Hệ thống lấy ngày đặt hàng, nhà cung cấp, người sử dụng, địa chỉ giao hàng, nguồn gốc và sổ nhật ký từ đơn mua hàng gốc.
Xem mục Create Alternative.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Đường dẫn menu: không có.

Danh mục cần khai báo trước:
*   Đơn mua hàng gốc
*   Nhà cung cấp

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù.

Các bước chính của chức năng:
1. Tạo mới công cụ để thiết lập các giá trị dự trù.
2. Nhấn nút Create Alternative để thực hiện các thao tác liên quan đến phương án thay thế.

> **Lưu ý:** Các hành vi sau khi nhấn nút **Create Alternative** chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Chọn nút Create Alternative.
2. Nhập thông tin vào trường Nhà cung cấp.
3. Lưu chứng từ.

Kết quả: Hệ thống tạo mới chứng từ với thông tin Nhà cung cấp đã nhập.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Tạo đơn mua hàng thay thế từ đơn mua hàng gốc

Kịch bản này mô tả việc tạo một đơn mua hàng mới dựa trên các thông tin từ đơn mua hàng hiện tại khi cần thay đổi phương án cung ứng.

1. Người dùng mở đơn mua hàng gốc và nhấn nút Create Alternative.
2. Hệ thống kiểm tra quyền hạn của người dùng và trạng thái của đơn hàng.
3. Hệ thống kiểm tra nhà cung cấp và các sản phẩm trong đơn mua hàng gốc. Nếu có cảnh báo chặn, hệ thống hiển thị thông báo lỗi: "The vendor you have selected or at least one of the products you are copying from the original order has a blocking warning on it and cannot be selected to create an alternative."
4. Nếu thỏa mãn điều kiện, hệ thống tự động lấy các thông tin sau từ đơn mua hàng gốc:
   - Ngày đặt hàng
   - Nhà cung cấp
   - Người sử dụng
   - Địa chỉ giao hàng
   - Nguồn gốc
   - Sổ nhật ký
5. Hệ thống tạo mới một đơn mua hàng với các thông tin trên.
6. Hệ thống loại bỏ liên kết với yêu cầu mua hàng cũ.
7. Hệ thống tự động tính toán lại mã thuế cho các dòng sản phẩm trên đơn mua hàng mới.
8. Hệ thống sinh đơn mua hàng mới ở trạng thái chưa xác định [?].
9. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

Số liệu minh họa:
- Đơn mua hàng gốc có 1 dòng sản phẩm với giá trị dự trù là 100.
- Sau khi nhấn Create Alternative, hệ thống tạo đơn mua hàng mới với các thông tin tương ứng từ đơn mua hàng gốc.
- Bút toán được ghi nhận theo các trường cấu hình của hệ thống.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 1 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đơn mua hàng gốc | Origin Po Id | Lưu đơn mua hàng gốc làm căn cứ tạo đơn mua hàng thay thế. | Chuẩn Odoo |
| Nhà cung cấp | Vendor | Chọn nhà cung cấp cho đơn mua hàng thay thế. | Chuẩn Odoo |
| Thông báo cảnh báo | Warning Messages | - | Chuẩn Odoo |
| Sao chép sản phẩm | Copy Products | Đánh dấu để sao chép số lượng sản phẩm từ đơn mua hàng gốc. | Chuẩn Odoo |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đơn mua hàng gốc | Người dùng nhập | - | - | Luôn sửa được |
| Nhà cung cấp | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Thông báo cảnh báo | Tự tính | tự tính từ Nhà cung cấp, Sao chép sản phẩm | - | Luôn sửa được |
| Sao chép sản phẩm | Người dùng nhập | mặc định True | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Sao chép sản phẩm: mặc định True

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create Alternative | luôn hiện | - | Chuẩn Odoo | có |

#### Create Alternative
- Kích hoạt: nút Create Alternative trên đơn mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: nếu người dùng thuộc nhóm có quyền cảnh báo mua hàng và đơn hàng bị chặn tạo mới, hệ thống báo "The vendor you have selected or at least one of the products you are copying from the original order has a blocking warning on it and cannot be selected to create an alternative."
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền và trạng thái chặn của đơn hàng.
  2. Hệ thống lấy các giá trị từ đơn mua hàng gốc bao gồm: ngày đặt hàng, nhà cung cấp, người sử dụng, địa chỉ giao hàng và nguồn gốc.
  3. Hệ thống lấy các dòng sản phẩm từ đơn mua hàng gốc.
  4. Hệ thống lấy thêm thông tin sổ nhật ký từ đơn mua hàng gốc.
  5. Hệ thống tạo đơn mua hàng mới với các giá trị đã lấy.
  6. Hệ thống tính toán lại mã thuế cho các dòng sản phẩm trên đơn mới.
- Dữ liệu tự lấy: ngày đặt hàng, nhà cung cấp, người sử dụng, địa chỉ giao hàng, nguồn gốc lấy từ đơn mua hàng gốc; sổ nhật ký lấy từ đơn mua hàng gốc
- Kết quả: sinh đơn mua hàng mới ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Create Alternative | "The vendor you have selected or at least one of the products you are copying from the original order has a blocking warning on it and cannot be selected to create an alternative." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện:
- Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
- Chưa xác định [?] trạng thái nào cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi người dùng thực hiện hành động tạo đơn mua thay thế, hệ thống cho phép tạo mới một đơn mua dựa trên các giá trị từ đơn mua gốc.

Hệ thống kiểm tra quyền hạn và điều kiện trước khi tạo:
- Người dùng phải thuộc nhóm có quyền cảnh báo mua hàng.
- Đơn mua hiện tại không được ở trạng thái bị chặn tạo.
- Nếu nhà cung cấp được chọn hoặc một trong các sản phẩm được sao chép từ đơn mua gốc có cảnh báo chặn, hệ thống sẽ hiển thị thông báo lỗi và không cho phép tạo đơn mua thay thế.

Hệ thống tự động thiết lập các thông tin cho đơn mua mới:
- Đơn mua mới được tạo với thông tin từ đơn mua gốc.
- Hệ thống loại bỏ liên kết với yêu cầu mua hàng cũ khi tạo đơn mua thay thế.
- Hệ thống tự động tính toán lại thuế cho các dòng sản phẩm trên đơn mua mới.

> **Lưu ý:** Hệ thống chỉ cho phép tạo đơn mua thay thế khi thỏa mãn điều kiện về quyền hạn và không bị chặn bởi cảnh báo nhà cung cấp hoặc sản phẩm.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người mua hàng có quyền Xem, Tạo, Sửa và Xóa đối với các yêu cầu mua hàng.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền: quyền truy cập mẫu dữ liệu được cộng gộp qua các nhóm, trong đó các quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Đối với dữ liệu đa công ty, mẫu dữ liệu này không có trường Công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy vượt phân quyền.

Vai trò Người mua hàng có quyền thực hiện các thao tác trên yêu cầu mua hàng [Code]. Các vai trò khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/purchase_requisition_create_alternative.md](../../_tech/ke_toan_tai_chinh/purchase_requisition_create_alternative.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
