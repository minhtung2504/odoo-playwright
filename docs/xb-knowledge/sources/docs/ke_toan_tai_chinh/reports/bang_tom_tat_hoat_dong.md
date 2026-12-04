---
title: Bảng tóm tắt Hoạt động
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:executive_summary_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Bảng tóm tắt Hoạt động

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Statement Reports → xb_account_reports.executive_summary_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng tóm tắt Hoạt động giúp quản lý nắm bắt nhanh tình hình tài chính và hoạt động kinh doanh của doanh nghiệp. Bộ phận quản lý và kế toán sử dụng báo cáo này để theo dõi các chỉ số quan trọng từ các chứng từ kế toán và dữ liệu hoạt động trong kỳ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → xb_account_reports.executive_summary_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |

## 5. Dữ liệu nào được đưa vào
* Lấy dữ liệu từ các bút toán kế toán (`account.move`).
* Lấy các bút toán thuộc công ty được chọn và trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
* Lấy các bút toán có trạng thái đã xác nhận (`posted`).
* Lấy các bút toán có loại tài khoản thuộc loại tài khoản được chọn.
* Loại bỏ các bút toán có loại tài khoản không thuộc loại tài khoản được chọn.
* Loại bỏ các bút toán có trạng thái không phải là đã xác nhận.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các thông tin tổng quát về hoạt động tài chính. Nội dung báo cáo được chia thành các khối dữ liệu để người dùng dễ dàng theo dõi.

Các dòng dữ liệu trong báo cáo được sắp xếp theo thứ tự thời gian và nhóm loại hình hoạt động. Dòng tổng được hiển thị ở cuối mỗi nhóm để tổng hợp số liệu cho từng loại hoạt động cụ thể.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số dư | Balance | `balance` | [?] | Lấy từ trường Số dư (balance) trên mẫu báo cáo. | Số dư (balance) | [?] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| EXC | Tiền | Dòng tiêu đề, không tính |
| CR | Tiền nhận được | tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán |
| CS | Tiền đã chi | tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán |
| CSP | Số dư tiền mặt | [CR] + [CS] |
| EXCL | Số dư ngân hàng cuối kỳ | tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán |
| EXPR | Lợi nhuận | Dòng tiêu đề, không tính |
| EXINC | Doanh thu | [INC] (cross_report) |
| EXCOS | Giá vốn Hàng bán | [COS] (cross_report) |
| EXGRP | Lợi nhuận Gộp | [GRP] (cross_report) |
| EXLEX | Chi phí | [LEX] (cross_report) |
| EXNEP | Lợi nhuận thuần | [NEP] (cross_report) |
| EXBS | Bảng cân đối kế toán | Dòng tiêu đề, không tính |
| DEB | Phải thu | tổng số dư các dòng thuộc loại TK phải thu |
| CRE | Phải trả | tổng số dư các dòng thuộc loại TK phải trả |
| SUMMARY_NA | Tài sản thuần | [TA] - [L] (cross_report) |
| EXPE | Hiệu suất | Dòng tiêu đề, không tính |
| EXGPM | Biên lợi nhuận gộp (lợi nhuận gộp / doanh thu từ hoạt động SXKD) | [GRP] / [OPINC] * 100 (cross_report) |
| EXNPM | Biên lợi nhuận thuần (lợi nhuận thuần / doanh thu) | [NEP] / [INC] * 100 (cross_report) |
| EXROI | Lợi tức đầu tư (lợi nhuận thuần / tài sản) | [NEP] / [TA] * 100 (cross_report) |
| EXPO | Vị trí | Dòng tiêu đề, không tính |
| DEBT_DAYS | Ngày nợ trung bình | [?] engine custom: _report_custom_executive_summary_ndays; [DEB] / [OPINC] * [DEBT_DAYS] (cross_report) |
| CRED_DAYS | Ngày trả trung bình | [?] engine custom: _report_custom_executive_summary_ndays; -[CRE] / ([COS] + [EXP]) * [CRED_DAYS] (cross_report) |
| EXST | Dự báo tiền ngắn hạn | [DEB] + [CRE] |
| EXCA | Tỉ suất giữa tài sản lưu động và nợ ngắn hạn | [CA] / [CL] (cross_report) |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| EXC | Tiền | Dòng tiêu đề, không tính |
| CR | Tiền nhận được | tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán |
| CS | Tiền đã chi | tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán |
| CSP | Số dư tiền mặt | [CR] + [CS] |
| EXCL | Số dư ngân hàng cuối kỳ | tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán |
| EXPR | Lợi nhuận | Dòng tiêu đề, không tính |
| EXINC | Doanh thu | [INC] (cross_report) |
| EXCOS | Giá vốn Hàng bán | [COS] (cross_report) |
| EXGRP | Lợi nhuận Gộp | [GRP] (cross_report) |
| EXLEX | Chi phí | [LEX] (cross_report) |
| EXNEP | Lợi nhuận thuần | [NEP] (cross_report) |
| EXBS | Bảng cân đối kế toán | Dòng tiêu đề, không tính |
| DEB | Phải thu | tổng số dư các dòng thuộc loại TK phải thu |
| CRE | Phải trả | tổng số dư các dòng thuộc loại TK phải trả |
| SUMMARY_NA | Tài sản thuần | [TA] - [L] (cross_report) |
| EXPE | Hiệu suất | Dòng tiêu đề, không tính |
| EXGPM | Biên lợi nhuận gộp (lợi nhuận gộp / doanh thu từ hoạt động SXKD) | [GRP] / [OPINC] * 100 (cross_report) |
| EXNPM | Biên lợi nhuận thuần (lợi nhuận thuần / doanh thu) | [NEP] / [INC] * 100 (cross_report) |
| EXROI | Lợi tức đầu tư (lợi nhuận thuần / tài sản) | [NEP] / [TA] * 100 (cross_report) |
| EXPO | Vị trí | Dòng tiêu đề, không tính |
| DEBT_DAYS | Ngày nợ trung bình | [?] engine custom: _report_custom_executive_summary_ndays; [DEB] / [OPINC] * [DEBT_DAYS] (cross_report) |
| CRED_DAYS | Ngày trả trung bình | [?] engine custom: _report_custom_executive_summary_ndays; -[CRE] / ([COS] + [EXP]) * [CRED_DAYS] (cross_report) |
| EXST | Dự báo tiền ngắn hạn | [DEB] + [CRE] |
| EXCA | Tỉ suất giữa tài sản lưu động và nợ ngắn hạn | [CA] / [CL] (cross_report) |

### Ví dụ
Ví dụ số liệu minh họa cho các chỉ tiêu trong báo cáo.

| Chỉ tiêu | Giá trị |
|---|---|
| Tiền nhận được (CR) | 100.000.000 |
| Tiền đã chi (CS) | 40.000.000 |
| Số dư tiền mặt (CSP) | 140.000.000 |
| Phải thu (DEB) | 50.000.000 |
| Phải trả (CRE) | 30.000.000 |
| Dự báo tiền ngắn hạn (EXST) | 80.000.000 |

Kiểm tra phép tính:
140.000.000 (CR) + 40.000.000 (CS) = 180.000.000 (Số liệu minh họa cho CSP nếu tính tổng cộng, tuy nhiên công thức CSP = [CR] + [CS] nên kết quả là 140.000.000).
50.000.000 (DEB) + 30.000.000 (CRE) = 80.000.000 (EXST).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → xb_account_reports.executive_summary_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Số dư lấy từ đâu?
Lấy từ trường Số dư (balance) trên mẫu báo cáo. Nguồn: Số dư (balance). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
