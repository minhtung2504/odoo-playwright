# Báo cáo: Vay và cho vay

**Lĩnh vực:** Kế toán – Tài chính · **Ai dùng:** Kế toán công nợ vay, Trưởng bộ phận tài chính, Quản trị.

## 1. Loan Report & Analysis (Phân tích vay/cho vay)
- **Mở ở:** Kế toán → Báo cáo → Loan → Loan Analysis (chỉ nhóm Administrator).
- **Mục đích:** nhìn tổng thể số tiền vay/cho vay theo hợp đồng để điều hành dòng tiền và công nợ.
- **Cách xem:** Pivot (bảng chéo), Graph (biểu đồ), Search (lọc).
- **Số liệu lấy từ:** hợp đồng vay/cho vay (mục [Hợp đồng cho vay](../models/loan_lending_order.md)).
- **Cột thường dùng:** Số hợp đồng (Contract), Đối tác, Số tiền cho vay, Đã giải ngân, Còn phải giải ngân, Đã thu hồi gốc, Tình trạng hóa đơn lãi.
- **Cách đọc:** Còn phải giải ngân = Số tiền cho vay − Đã giải ngân. Tổng các hợp đồng nên khớp với tổng trên màn hình hợp đồng.

*Ví dụ minh họa:* Hợp đồng A cho vay 1 tỷ, đã giải ngân 600 triệu → báo cáo hiện Còn phải giải ngân 400 triệu.

## 2. Phân tích thanh toán vay (Loan Payment Analysis)
- **Mục đích:** theo dõi các khoản thanh toán giải ngân và thu hồi gốc theo kỳ.
- **Số liệu lấy từ:** chứng từ thanh toán gắn với hợp đồng vay/cho vay.
- **Cách dùng:** đối chiếu với lịch giải ngân và lịch thu hồi gốc trong từng hợp đồng.
