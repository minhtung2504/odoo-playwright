---
title: oi_risk_management.risk
linh_vuc: -
loai: chung_tu
model: oi_risk_management.risk
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# oi_risk_management.risk

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ quản lý rủi ro
- [Ai thao tác](#phân-quyền): Người dùng quản lý rủi ro
- [Quy trình](#quy-trình): Người dùng tạo mới, gửi yêu cầu, phê duyệt, từ chối hoặc đưa về bản thảo
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Submit, Approve, Reject, Reset to draft, Change Status, Xem phiên bản
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### oi_risk_management.risk: Phiếu rủi ro: Làm thế nào để đưa một rủi ro trở về bản thảo?
Cách hỏi khác: Cách đưa rủi ro về bản thảo; Làm sao để Reset to draft
Người dùng thuộc nhóm risk manager thực hiện nhấn nút Reset to draft. Hệ thống sẽ chuyển trạng thái phiếu về dự thảo, tạo bản sao của phiếu với trạng thái snapshot và cập nhật phiên bản mới cho phiếu hiện tại bằng cách cộng thêm 0.1 vào phiên bản hiện tại. Xem mục Đưa về bản thảo.

#### oi_risk_management.risk: Phiếu rủi ro: Nút Approve và Reject có tác dụng gì?
Cách hỏi khác: Chức năng nút Approve và Reject; Bấm nút Approve và Reject thì sao
Người dùng thuộc nhóm risk manager thực hiện nhấn nút Approve để chuyển chứng từ sang trạng thái đã phê duyệt hoặc nhấn nút Reject để chứng từ bị từ chối. Xem mục Phê duyệt và Từ chối.

#### oi_risk_management.risk: Phiếu rủi ro: Làm thế nào để xem các phiên bản của rủi ro?
Cách hỏi khác: Cách xem phiên bản rủi ro; Xem phiên bản như thế nào
Người dùng nhấn nút Xem phiên bản khi Original Risk Id khác sai. Hệ thống sẽ hiển thị các phiên bản liên quan. Xem mục Xem phiên bản.

#### oi_risk_management.risk: Phiếu rủi ro: Làm thế nào để thay đổi trạng thái của rủi ro?
Cách hỏi khác: Cách đổi trạng thái rủi ro; Thay đổi trạng thái như thế nào
Người dùng nhấn nút Change Status để thay đổi trạng thái chứng từ. Trạng thái chứng từ sẽ thay đổi theo lựa chọn. Xem mục Thay đổi trạng thái.

#### oi_risk_management.risk: Đánh giá rủi ro: hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: các trường tự động điền khi tạo mới; thông tin mặc định khi tạo mới
Hệ thống tự điền các thông tin sau:
- Version: mặc định 1.0
- Version Date: mặc định thời điểm hiện tại
- Active: mặc định True
- Is Board: mặc định False
- Risk Evaluation Line Ids: tự điền lúc tạo mới
Xem mục Giá trị tự động điền.

#### oi_risk_management.risk: Đánh giá rủi ro: khi thay đổi phòng ban hoặc người chịu trách nhiệm thì hệ thống cập nhật gì?
Cách hỏi khác: đổi phòng ban thì gì thay đổi; đổi người chịu trách nhiệm thì gì thay đổi
Khi đổi Department Id, hệ thống điền Owner Id và Responsible.
Khi đổi Responsible, hệ thống điền Owner Id.
Xem mục Giá trị tự động điền.

#### oi_risk_management.risk: Đánh giá rủi ro: nút Reset to draft thực hiện những hành động gì?
Cách hỏi khác: nút Đặt lại bản thảo làm gì; chức năng Reset to draft
Hệ thống chuyển trạng thái phiếu về dự thảo, tạo bản sao của phiếu với trạng thái snapshot và cập nhật phiên bản mới cho phiếu hiện tại bằng cách cộng thêm 0.1 vào phiên bản hiện tại và cập nhật ngày phiên bản là thời điểm hiện tại.
Xem mục Nút bấm và chức năng.

#### oi_risk_management.risk: Đánh giá rủi ro: ai có quyền xem và chỉnh sửa bản ghi rủi ro?
Cách hỏi khác: quyền xem và sửa rủi ro; quyền truy cập bản ghi rủi ro
Người dùng thuộc nhóm Quản trị rủi ro có quyền xem, tạo, chỉnh sửa và xóa trên mọi bản ghi.
Người dùng rủi ro chỉ được xem và chỉnh sửa bản ghi thuộc quyền quản lý của chính họ.
Xem mục Phân quyền.

#### oi_risk_management.risk: Đánh giá rủi ro: các trường nào không được phép sửa bằng tay?
Cách hỏi khác: trường nào bị khóa; không sửa được trường nào
Các trường Original Risk Id, Version và Version Date không được sửa tay.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu Risk Management ‣ Risks để quản lý các rủi ro.

Các danh mục cần khai báo trước gồm:
* Original Risk Id
* Owner Id
* Category Id
* Department Id
* Severity Line Id
* Likelihood Line Id
* Control Effectiveness Id
* Responsible

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Người dùng thực hiện các thao tác trên màn hình để kích hoạt nút **Submit**.
2. Người dùng thực hiện các thao tác trên màn hình để kích hoạt nút **Approve**.
3. Người dùng thực hiện các thao tác trên màn hình để kích hoạt nút **Reject**.
4. Người dùng thực hiện các thao tác trên màn hình để kích hoạt nút **Reset to draft**.
5. Người dùng thực hiện các thao tác trên màn hình để kích hoạt nút **Open Versions** khi Original Risk Id khác sai.
6. Người dùng thực hiện các thao tác trên màn hình để kích hoạt nút **Change Status**.

> **Lưu ý:** Các điều kiện hiển thị và hành vi của các nút **Submit**, **Approve**, **Reject**, **Reset to draft**, **Open Versions** và **Change Status** chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Risks, Board Approval, All, Board hoặc Exco để tạo mới chứng từ.
2. Nhập các thông tin bắt buộc:
   - Name
   - Activity Id
   - Department Id
3. Nhấn nút Submit để gửi yêu cầu.
Kết quả: Hệ thống ghi nhận thông tin cơ bản và chuyển trạng thái chứng từ.

### Phê duyệt
1. Người dùng thuộc nhóm risk manager thực hiện phê duyệt.
2. Nhấn nút Approve.
Kết quả: Chứng từ được chuyển sang trạng thái đã phê duyệt.

### Từ chối
1. Người dùng thuộc nhóm risk manager thực hiện từ chối.
2. Nhấn nút Reject.
Kết quả: Chứng từ bị từ chối.

### Đưa về bản thảo
1. Người dùng thuộc nhóm risk manager thực hiện đưa chứng từ về bản thảo.
2. Nhấn nút Reset to draft.
Kết quả: Trạng thái chứng từ trở về bản thảo [?].

### Thay đổi trạng thái
1. Nhấn nút Change Status để thay đổi trạng thái chứng từ.
Kết quả: Trạng thái chứng từ thay đổi theo lựa chọn.

### Xem phiên bản
1. Nhấn nút Xem phiên bản khi Original Risk Id khác sai.
Kết quả: Hệ thống hiển thị các phiên bản liên quan.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản Reset to draft
Người dùng thực hiện các thao tác trên màn hình để kích hoạt nút Reset to draft trên phiếu quản trị rủi ro.

1. Người dùng kiểm tra điều kiện trước của hệ thống (chưa xác định [?]).
2. Người dùng nhấn nút Reset to draft.
3. Hệ thống chuyển trạng thái phiếu về dự thảo.
4. Hệ thống tạo bản sao của phiếu với trạng thái snapshot.
5. Hệ thống cập nhật phiên bản mới cho phiếu hiện tại bằng cách cộng thêm 0.1 vào phiên bản hiện tại và cập nhật ngày phiên bản là thời điểm hiện tại.
6. Hệ thống sinh bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Phiếu hiện tại có phiên bản là 1.0.
- Sau khi thực hiện, phiên bản mới là 1.1.
- Hệ thống ghi chatter.

> **Lưu ý:** Điều kiện trước của nút **Reset to draft** chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (34 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Snapshot Ids | Snapshot Ids | - | Tùy chỉnh Xboss |
| Snapshots Count | Snapshots Count | - | Tùy chỉnh Xboss |
| Original Risk Id | Original Risk Id | - | Tùy chỉnh Xboss |
| Version | Version | - | Tùy chỉnh Xboss |
| Version Date | Version Date | - | Tùy chỉnh Xboss |
| Active | Active | - | Tùy chỉnh Xboss |
| Name | Name | - | Tùy chỉnh Xboss |
| Description | Description | - | Tùy chỉnh Xboss |
| Main Cause | Main Cause | - | Tùy chỉnh Xboss |
| Owner Id | Owner Id | - | Tùy chỉnh Xboss |
| Owner Employee Ids | Owner Employee Ids | - | Tùy chỉnh Xboss |
| Target Date | Target Date | - | Tùy chỉnh Xboss |
| Uncertainty | Uncertainty | - | Tùy chỉnh Xboss |
| Consequences | Consequences | - | Tùy chỉnh Xboss |
| Is Board | Is Board | - | Tùy chỉnh Xboss |
| Tag Ids | Tag Ids | - | Tùy chỉnh Xboss |
| Category Id | Category Id | - | Tùy chỉnh Xboss |
| Department Id | Department Id | - | Tùy chỉnh Xboss |
| Risk Analysis Line Ids | Risk Analysis Line Ids | - | Tùy chỉnh Xboss |
| Risk Evaluation Line Ids | Risk Evaluation Line Ids | - | Tùy chỉnh Xboss |
| Severity Line Id | Severity Line Id | - | Tùy chỉnh Xboss |
| Likelihood Line Id | Likelihood Line Id | - | Tùy chỉnh Xboss |
| Control Effectiveness Id | Control Effectiveness Id | - | Tùy chỉnh Xboss |
| Control Effectiveness Risk Criteria Ids | Control Effectiveness Risk Criteria Ids | - | Tùy chỉnh Xboss |
| Inherent Risk Total Score | Inherent Risk Total Score | - | Tùy chỉnh Xboss |
| Current Risk Total Score | Current Risk Total Score | - | Tùy chỉnh Xboss |
| Residual Risk Total Score | Residual Risk Total Score | - | Tùy chỉnh Xboss |
| Main Risk Total Score | Main Risk Total Score | - | Tùy chỉnh Xboss |
| Is Assessment Complete | Is Assessment Complete | - | Tùy chỉnh Xboss |
| Report Files | Report Files | - | Tùy chỉnh Xboss |
| Date From | Date From | - | Tùy chỉnh Xboss |
| Date To | Date To | - | Tùy chỉnh Xboss |
| Extension Of Completion Date | Extension Of Completion Date | - | Tùy chỉnh Xboss |
| Responsible | Responsible | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Snapshot Ids | Người dùng nhập | - | - | Luôn sửa được |
| Snapshots Count | Tự tính | tự tính từ Snapshot Ids | - | Luôn sửa được |
| Original Risk Id | Hệ thống điền | - | - | Không sửa tay |
| Version | Hệ thống điền | mặc định 1.0 | - | Không sửa tay |
| Version Date | Hệ thống điền | mặc định fields.Datetime.now | - | Không sửa tay |
| Active | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Name | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Description | Tự tính | tự tính từ Name, Main Cause, Consequences | - | Khóa khi luôn khóa trên một số màn hình |
| Main Cause | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Owner Id | Người dùng nhập | điền khi đổi Department Id; điền khi đổi Responsible | Khi theo điều kiện trên màn hình | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Owner Employee Ids | Tự lấy | lấy từ Owner Id | - | Luôn sửa được |
| Target Date | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Uncertainty | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Consequences | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Is Board | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Tag Ids | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Category Id | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Department Id | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Risk Analysis Line Ids | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Risk Evaluation Line Ids | Người dùng nhập | tự điền lúc tạo mới | - | Khóa khi theo điều kiện trên màn hình |
| Severity Line Id | Tự tính | tự tính từ Risk Evaluation Line Ids (có lưu) | - | Luôn sửa được |
| Likelihood Line Id | Tự tính | tự tính từ Risk Evaluation Line Ids (có lưu) | - | Luôn sửa được |
| Control Effectiveness Id | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Control Effectiveness Risk Criteria Ids | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Inherent Risk Total Score | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Current Risk Total Score | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Residual Risk Total Score | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Main Risk Total Score | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Is Assessment Complete | Tự tính | tự tính từ Control Effectiveness Id | - | Luôn sửa được |
| Report Files | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Date From | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Date To | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Extension Of Completion Date | Người dùng nhập | - | - | Luôn sửa được |
| Responsible | Người dùng nhập | điền khi đổi Department Id | - | Khóa khi theo điều kiện trên màn hình |



## Giá trị tự động điền

Lúc tạo mới:
- Version: mặc định 1.0
- Version Date: mặc định fields.Datetime.now
- Active: mặc định True
- Is Board: mặc định False
- Risk Evaluation Line Ids: tự điền lúc tạo mới

Khi chọn hoặc đổi trường trên form:
- Khi đổi Department Id: hệ thống điền Owner Id, Responsible
- Khi đổi Responsible: hệ thống điền Owner Id

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Severity Line Id, Likelihood Line Id, Inherent Risk Total Score, Current Risk Total Score, Residual Risk Total Score, Main Risk Total Score

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi theo điều kiện trên màn hình | risk manager | - | có |
| Reject | ẩn khi theo điều kiện trên màn hình | risk manager | - | có |
| Reset to draft | ẩn khi theo điều kiện trên màn hình | risk manager | Tùy chỉnh Xboss | có |
| action_open_versions | ẩn khi Original Risk Id khác sai | - | Tùy chỉnh Xboss | có |
| Change Status | luôn hiện | - | - | có |

#### Submit
- Kích hoạt: nút Submit trên phiếu quản lý rủi ro
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Người chịu trách nhiệm phải được thiết lập. Thiếu thì hệ thống báo "Responsible should be set before confirming."
- Các bước xử lý:
  1. Kiểm tra trường Người chịu trách nhiệm
  2. Thực thi các bước xác nhận mặc định của hệ thống
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Phiếu Versions trên phiếu rủi ro
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Original Risk Id khác sai
- Các bước xử lý:
  1. Hệ thống lấy hành động từ cấu hình list_of_risks_action
  2. Hệ thống cập nhật ngữ cảnh hành động với các giá trị sau:
     - button_edit_enabled: False
     - active_test: False
  3. Hệ thống cập nhật hành động với các thông tin sau:
     - context: ngữ cảnh vừa cập nhật
     - bộ lọc: lọc theo Original Risk Id bằng với ID của phiếu hiện tại
     - display_name: Versions
  4. Hệ thống trả về hành động để chuyển hướng người dùng
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reset to draft
- Kích hoạt: nút Reset to draft trên phiếu quản trị rủi ro
- Ai được chạy: risk manager. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống chuyển trạng thái phiếu về dự thảo
  2. Hệ thống tạo bản sao của phiếu với trạng thái snapshot
  3. Hệ thống cập nhật phiên bản mới cho phiếu hiện tại bằng cách cộng thêm 0.1 vào phiên bản hiện tại và cập nhật ngày phiên bản là thời điểm hiện tại
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành dự thảo; sinh phiếu quản trị rủi ro ở trạng thái snapshot; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Original Risk Id | Không sửa tay |
| Version | Không sửa tay |
| Version Date | Không sửa tay |
| Name | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Description | Khóa khi luôn khóa trên một số màn hình |
| Main Cause | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Owner Id | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Target Date | Khóa khi theo điều kiện trên màn hình |
| Uncertainty | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Consequences | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Tag Ids | Khóa khi theo điều kiện trên màn hình |
| Category Id | Khóa khi theo điều kiện trên màn hình |
| Department Id | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Risk Analysis Line Ids | Khóa khi theo điều kiện trên màn hình |
| Risk Evaluation Line Ids | Khóa khi theo điều kiện trên màn hình |
| Control Effectiveness Id | Khóa khi theo điều kiện trên màn hình |
| Control Effectiveness Risk Criteria Ids | Khóa khi luôn khóa trên một số màn hình |
| Inherent Risk Total Score | Khóa khi luôn khóa trên một số màn hình |
| Current Risk Total Score | Khóa khi luôn khóa trên một số màn hình |
| Residual Risk Total Score | Khóa khi luôn khóa trên một số màn hình |
| Report Files | Khóa khi theo điều kiện trên màn hình |
| Date From | Khóa khi theo điều kiện trên màn hình |
| Date To | Khóa khi theo điều kiện trên màn hình |
| Responsible | Khóa khi theo điều kiện trên màn hình |

Hệ thống chưa xác định [?] điều kiện để thêm mới hoặc sửa đổi chứng từ.
Hệ thống chưa xác định [?] trạng thái cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo liên quan

List of Risks
*   Vị trí mở: chưa xác định [?]
*   Người xem: chưa xác định [?]
*   Tham số lọc: chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: chưa xác định [?]
*   Định dạng: chưa xác định [?]
*   Khổ giấy: chưa xác định [?]
*   In nhiều bản ghi: chưa xác định [?]
*   Ngôn ngữ in: chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: chưa xác định [?]

List of Risks
*   Vị trí mở: chưa xác định [?]
*   Người xem: chưa xác định [?]
*   Tham số lọc: chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: chưa xác định [?]
*   Định dạng: chưa xác định [?]
*   Khổ giấy: chưa xác định [?]
*   In nhiều bản ghi: chưa xác định [?]
*   Ngôn ngữ in: chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: chưa xác định [?]

Board List of Risks
*   Vị trí mở: chưa xác định [?]
*   Người xem: chưa xác định [?]
*   Tham số lọc: chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: chưa xác định [?]
*   Định dạng: chưa xác định [?]
*   Khổ giấy: chưa xác định [?]
*   In nhiều bản ghi: chưa xác định [?]
*   Ngôn ngữ in: chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: chưa xác định [?]

Exco List of Risks
*   Vị trí mở: chưa xác định [?]
*   Người xem: chưa xác định [?]
*   Tham số lọc: chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: chưa xác định [?]
*   Định dạng: chưa xác định [?]
*   Khổ giấy: chưa xác định [?]
*   In nhiều bản ghi: chưa xác định [?]
*   Ngôn ngữ in: chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: chưa xác định [?]

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| risk manager | có | có | có | có |
| risk user | có | có | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị rủi ro có quyền xem, tạo, chỉnh sửa và xóa trên mọi bản ghi. Người dùng rủi ro chỉ được xem và chỉnh sửa bản ghi thuộc quyền quản lý của chính họ. Quy tắc lọc áp dụng cho nhóm Người dùng rủi ro đảm bảo dữ liệu hiển thị dựa trên ID người chịu trách nhiệm. Hệ thống áp dụng quy tắc lọc theo phòng ban cho tất cả người dùng, cho phép xem bản ghi không có phòng ban hoặc thuộc phòng ban của chính họ.

Quyền truy cập được gộp từ quyền nhóm và quy tắc lọc. Các quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Các nút Duyệt, Từ chối và Đặt lại bản thảo bị ẩn với người dùng thông thường. Một số chức năng chạy vượt phân quyền như Tạo ảnh chụp và Tính toán tổng điểm rủi ro chính.

> **Lưu ý:** Người dùng rủi ro chỉ có quyền xem và chỉnh sửa bản ghi cá nhân, không có quyền xóa hoặc tạo mới [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Snapshot Ids | Danh sách dòng con của chứng từ | - |
| Owner Employee Ids | Danh sách dòng con của chứng từ | - |
| Risk Analysis Line Ids | Danh sách dòng con của chứng từ | - |
| Risk Evaluation Line Ids | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-021 | Hệ thống sử dụng tham chiếu cứng đến hành động Danh sách rủi ro để hiển thị phiên bản, nhưng hành động này có thể bị thay đổi hoặc xóa bỏ trong tương lai. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/oi_risk_management_risk.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành động này là cần thiết để điều hướng người dùng đến danh sách phiên bản. |
| HT-HC-022 | Hệ thống sử dụng quyền hệ thống để xóa bỏ các thông tin liên quan đến người theo dõi tin nhắn của bản ghi hiện tại khi tạo bản sao của rủi ro. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/oi_risk_management_risk.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-023 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình loại rủi ro chính từ tham số cấu hình hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/oi_risk_management_risk.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-024 | Trường Snapshot IDs không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán số lượng Snapshot. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/oi_risk_management_risk.md#trường) | Giữ nguyên vì trường này phục vụ việc tính toán số lượng Snapshot. |
| HT-HC-025 | Trường Hoạt động không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì đây là trường dữ liệu bổ trợ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/oi_risk_management_risk.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/oi_risk_management_risk.md](../../_tech/hanh_chinh/oi_risk_management_risk.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
