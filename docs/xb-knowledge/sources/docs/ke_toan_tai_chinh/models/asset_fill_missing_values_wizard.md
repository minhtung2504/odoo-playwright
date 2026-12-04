---
title: Điền giá trị còn thiếu đến tài sản
linh_vuc: Kế toán – Tài sản cố định
loai: wizard
model: asset.fill.missing.values.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Điền giá trị còn thiếu đến tài sản

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Điền giá trị còn thiếu đến tài sản
- [Ai thao tác](#phân-quyền): chưa xác định [?]
- [Quy trình](#quy-trình): Nhấn nút Fill để cập nhật thông tin
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Fill cập nhật giá trị tài sản khi ở trạng thái dự thảo hoặc đang mở
- [Chặn chính](#quy-tắc-chặn): Báo lỗi khi chọn nhiều hơn một tài sản hoặc tài sản không ở trạng thái dự thảo hoặc đang mở
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Điền giá trị còn thiếu đến tài sản: Tại sao hệ thống báo lỗi khi nhấn nút Fill?
Cách hỏi khác: -
Tại sao không bấm được nút Fill; lỗi nút Fill
Hệ thống báo lỗi nếu tài sản không ở trạng thái dự thảo hoặc đang mở. Hệ thống báo "You may only fill missing values to one asset that in draft / open state!".
Xem mục Nút bấm và chức năng.

#### Điền giá trị còn thiếu đến tài sản: Nút Fill có tác dụng gì?
Cách hỏi khác: -
Nút Fill làm gì; chức năng nút Fill
Nút Fill cập nhật các giá trị còn thiếu trên tài sản. Hệ thống kiểm tra số lượng tài sản được chọn, kiểm tra trạng thái tài sản, chuẩn bị các giá trị cần cập nhật và ghi dữ liệu mới vào tài sản. Tài sản được cập nhật giá trị và không sinh chứng từ mới.
Xem mục Nút bấm và chức năng.

#### Điền giá trị còn thiếu đến tài sản: Hệ thống có cho phép hoàn tác sau khi bấm nút Fill không?
Cách hỏi khác: -
Có thể hoàn tác không; hủy bỏ nút Fill
Không hoàn tác được.
Xem mục Nút bấm và chức năng.

#### Điền giá trị còn thiếu đến tài sản: hệ thống báo lỗi gì khi chọn nhiều tài sản?
Cách hỏi khác: -
Hệ thống báo "You may only fill missing values to one asset at a time!". Xem mục Quy tắc chặn.

#### Điền giá trị còn thiếu đến tài sản: hệ thống báo lỗi gì khi tài sản không đúng trạng thái?
Cách hỏi khác: -
Hệ thống báo "You may only fill missing values to one asset that in draft / open state!". Xem mục Quy tắc chặn.

#### Điền giá trị còn thiếu đến tài sản: các giá trị nào được tự động điền?
Cách hỏi khác: -
Ngày khấu hao đầu tiên được tự điền lúc tạo mới. Xem mục Giá trị tự động điền.

#### Điền giá trị còn thiếu đến tài sản: ai có quyền thực hiện?
Cách hỏi khác: -
Vai trò Quản lý tài sản có quyền Đọc, Ghi, Tạo và Xóa đối với mẫu dữ liệu điền giá trị còn thiếu. Các vai trò khác chưa xác định [?]. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Điền giá trị còn thiếu đến tài sản

Nhấn nút Fill để cập nhật thông tin.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | Fill | - | - |

> **Lưu ý:** Hệ thống chưa xác định hành vi của nút Fill [?].

## Hướng dẫn thao tác

1. Nhấn nút Fill.
2. Hệ thống cập nhật các giá trị còn thiếu đến tài sản.

Kết quả: Các trường dữ liệu còn thiếu trên tài sản được cập nhật.

## Kịch bản minh họa

Người dùng chọn một tài sản đang ở trạng thái Dự thảo và thực hiện điền các giá trị còn thiếu.

1. Người dùng chọn tài sản và nhấn nút Fill.
2. Hệ thống kiểm tra số lượng tài sản được chọn. Nếu chọn nhiều hơn một tài sản, hệ thống báo lỗi: "You may only fill missing values to one asset at a time!".
3. Hệ thống kiểm tra trạng thái tài sản. Nếu tài sản không ở trạng thái Dự thảo hoặc Đang mở, hệ thống báo lỗi: "You may only fill missing vào một tài sản ở trạng thái dự thảo / đang mở!".
4. Hệ thống chuẩn bị các giá trị tài sản cần cập nhật.
5. Hệ thống ghi dữ liệu mới vào tài sản.
6. Tài sản được cập nhật giá trị mới.

Số liệu minh họa:
- Tài sản ban đầu: Giá trị còn thiếu chưa xác định [?].
- Sau khi nhấn nút Fill: Tài sản được cập nhật giá trị mới dựa trên dữ liệu người dùng nhập.

Bút toán:
- Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

> **Lưu ý:** Hệ thống chưa xác định hành vi của nút **Fill** [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Ngày khấu khao đầu tiên | First Accounting Date | Ngày kế toán đầu tiên của tài sản. | Tùy chỉnh Xboss |
| Số lô/sê-ri | Lot/Seria Number | Số lô hoặc số sê-ri của sản phẩm. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Ngày khấu khao đầu tiên | Người dùng nhập | tự điền lúc tạo mới | - | Luôn sửa được |
| Số lô/sê-ri | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Ngày khấu khao đầu tiên: tự điền lúc tạo mới

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Fill | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Fill
- Kích hoạt: nút Fill trên Chứng từ Điền giá trị còn thiếu đến tài sản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tài sản phải ở trạng thái dự thảo hoặc đang mở. Nếu không thỏa mãn hệ thống báo "You may only fill missing values to one asset that in draft / open state!"
- Các bước xử lý:
  1. Hệ thống kiểm tra số lượng tài sản được chọn, nếu chọn nhiều hơn một tài sản hệ thống báo "You may only fill missing values to one asset at a time!"
  2. Hệ thống kiểm tra trạng thái của tài sản, chỉ cho phép thực hiện với tài sản ở trạng thái dự thảo hoặc đang mở.
  3. Hệ thống chuẩn bị các giá trị tài sản cần cập nhật.
  4. Hệ thống thực hiện ghi dữ liệu mới vào tài sản.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Tài sản được cập nhật giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Fill | "You may only fill missing values to one asset at a time!" | [?] |
| Bấm nút Fill | "You may only fill missing values to one asset that in draft / open state!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện thay đổi

*   Thêm/Xóa: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

Điền giá trị còn thiếu đến tài sản

Chưa xác định [?].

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
| asset manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn dựa trên nhóm người dùng. Một số chức năng thực hiện vượt phân quyền để đảm bảo nghiệp vụ. Vai trò Quản lý tài sản có quyền Đọc, Ghi, Tạo và Xóa đối với mẫu dữ liệu điền giá trị còn thiếu [Code]. Các vai trò khác [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-080 | Hệ thống sử dụng quyền hệ thống để lấy giá trị phân bổ phân tích cho ứng viên phát hiện hiện trạng khi người dùng có quyền phân tích kế toán. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu được lấy đúng từ tài sản cố định khi quyền truy cập của người dùng bị hạn chế. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/asset_fill_missing_values_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế để xử lý quyền truy cập dữ liệu. |
| HT-KT-081 | Hệ thống sử dụng quyền hệ thống để truy cập trường Phân bổ phân tích khi thực hiện chuẩn bị giá trị cho tài sản cố định. | Hường dữ liệu từ các bản ghi có hạn chế truy cập. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/asset_fill_missing_values_wizard.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-082 | Hệ thống sử dụng quyền hệ thống để thực hiện việc cập nhật giá trị cho tài sản cố định khi quyền ghi của người dùng hiện tại không đủ. | Việc sử dụng quyền hệ thống là cần thiết để đảm bảo dữ liệu được cập nhật thành công trong trường hợp người dùng không có quyền ghi trực tiếp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/asset_fill_missing_values_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cần thiết. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/asset_fill_missing_values_wizard.md](../../_tech/ke_toan_tai_chinh/asset_fill_missing_values_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
