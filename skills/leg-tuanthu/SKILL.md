---
name: leg-tuanthu
description: "Rà soát tuân thủ nhanh (checklist 5 điểm) trước khi ký/ban hành văn bản. Trigger: kiểm tra trước ký, tuân thủ, checklist pháp lý, review nhanh văn bản."
metadata:
  agents: ["LEG-ROUTER", "LEG-GOVN", "LEG-DRAFT", "LEG-CONTRACT", "LEG-CAPITAL", "LEG-COMPLY", "LEG-CRITIC"]
  law_refs: ["NQ 05/2023", "Luật DN 2020 Điều 167", "Nghị định 155/2020", "Điều lệ VGT", "Thông tư 99/2025/TT-BTC"]
---

# leg-tuanthu — Rà soát Tuân thủ Nhanh

## Mục đích
Checklist 5 điểm để bất kỳ agent nào tự kiểm tra output trước khi giao LEG-CRITIC hoặc giao user.

## Căn cứ pháp lý
- NQ 05/2023 (phân cấp thẩm quyền)
- Luật DN 2020 Điều 167 (giao dịch bên liên quan)
- Nghị định 155/2020/NĐ-CP Điều 120 (CBTT bất thường)
- Điều lệ VGT (phiên bản hiện hành)

## Checklist 5 điểm

### Điểm 1 — Thẩm quyền ký
- Người ký có đúng thẩm quyền theo NQ 05/2023 không?
- Nếu ủy quyền: Giấy ủy quyền còn hiệu lực không? Phạm vi có bao gồm giao dịch này không?
- **Cờ đỏ**: người ký không đúng thẩm quyền → KHÔNG ký

### Điểm 2 — Nội dung
- Có vi phạm Điều lệ VGT không?
- Có vi phạm Luật DN 2020 không?
- Có mâu thuẫn với quy chế nội bộ hiện hành không?
- **Cờ đỏ**: bất kỳ vi phạm nào → phải sửa

### Điểm 3 — Giao dịch bên liên quan
- Đối tác có thuộc danh sách bên liên quan (Luật DN 2020 Điều 167) không?
  - Thành viên HĐQT, BKS, TGĐ và người liên quan
  - Cổ đông lớn (> 5% vốn điều lệ)
  - Công ty con, công ty liên kết
- Nếu có: đã được HĐQT/ĐHĐCĐ phê duyệt chưa?
- **Cờ đỏ**: giao dịch bên liên quan chưa được phê duyệt đúng cấp → DỪNG

### Điểm 4 — CBTT
- Sự kiện này có kích hoạt nghĩa vụ CBTT bất thường (Nghị định 155/2020 Điều 120) không?
  - Thay đổi BLĐ → CBTT trong 24h
  - Giao dịch lớn (> 15% vốn điều lệ) → CBTT trong 24h
  - Quyết định HĐQT/ĐHĐCĐ trọng yếu → CBTT trong 24h
- Nếu có: đã lên lịch CBTT và phân công thực hiện chưa?
- **Cờ đỏ**: sự kiện CBTT mà chưa lên kế hoạch CBTT → báo ngay LEG-COMPLY

### Điểm 5 — Phân cấp nội bộ
- Đã đủ chữ ký xét duyệt cấp dưới chưa? (phòng chuyên môn, bộ phận pháp chế, tài chính...)
- Hồ sơ có đầy đủ tài liệu đính kèm không?
- Với văn bản trình HĐQT: có Tờ trình chuẩn + phân tích rủi ro không?
- **Cờ đỏ**: thiếu chữ ký/tài liệu bắt buộc → không trình

### Điểm 6 (bổ sung) — Hạch toán & hồ sơ lưu — chỉ áp dụng khi văn bản có tác động tài chính
Áp dụng cho: NQ chia cổ tức/trích quỹ, quyết định tăng/giảm vốn, góp vốn, vay, thanh lý TSCĐ, xử lý kiểm kê thiếu/thừa, xóa nợ, xử phạt/bồi thường.
- Văn bản có đủ căn cứ để kế toán ghi nhận đúng TK theo chế độ áp dụng (TT 99/2025 hoặc TT 133) không? Ví dụ: cổ tức TT 99 → TK 332; tiền góp chưa đủ ĐK ghi vốn → 3388; kiểm kê thiếu → 1381 chờ quyết định.
- Bộ hồ sơ lưu kèm theo có đủ không (theo cột "Hồ sơ lưu" của sổ tay định khoản trong `fin-lap-bctc-tt99`)?
- Thanh toán góp vốn vào DN khác có đi qua ngân hàng (không dùng tiền mặt) không?
- **Cờ vàng**: thiếu hồ sơ lưu → bổ sung trước khi chuyển kế toán; **Cờ đỏ**: nội dung buộc ghi nhận trái chế độ kế toán → sửa văn bản.

## Output format

```
KẾT QUẢ RÀ SOÁT TUÂN THỦ NHANH
Văn bản: [tên văn bản]
Ngày rà soát: [ngày]

✅ Điểm 1 — Thẩm quyền: [Đạt / CỜ ĐỎ]
   → [ghi chú nếu có vấn đề]

✅ Điểm 2 — Nội dung: [Đạt / CẦN SỬA]
   → [mô tả vấn đề nếu có]

✅ Điểm 3 — Bên liên quan: [Không có / Có — Đã phê duyệt / Có — CHƯA phê duyệt]
   → [chi tiết nếu có]

✅ Điểm 4 — CBTT: [Không phát sinh / Phát sinh — Đã lên kế hoạch]
   → [hạn CBTT nếu phát sinh]

✅ Điểm 5 — Phân cấp nội bộ: [Đủ / Còn thiếu: ...]

✅ Điểm 6 — Hạch toán & hồ sơ: [Không áp dụng / Đủ / Thiếu: ...]

KẾT LUẬN: [ĐẠT — CÓ THỂ TIẾN HÀNH] / [CẦN XỬ LÝ: danh sách vấn đề]
```
