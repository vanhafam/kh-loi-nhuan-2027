---
name: leg-tuanthu
description: "Rà soát tuân thủ nhanh (checklist 5 điểm) trước khi ký/ban hành văn bản. Trigger: kiểm tra trước ký, tuân thủ, checklist pháp lý, review nhanh văn bản."
agents:
- LEG-ROUTER
- LEG-GOVN
- LEG-DRAFT
- LEG-CONTRACT
- LEG-CAPITAL
- LEG-COMPLY
- LEG-CRITIC
law_refs:
- NQ 05/2023
- Luật DN 2020 Điều 167 (sửa đổi bởi Luật 76/2025/QH15)
- Nghị định 155/2020
- Điều lệ VGT
- Luật Phòng chống tham nhũng sửa đổi 2025 (hiệu lực 01/07/2026)
- NĐ 164/2026/NĐ-CP (kiểm soát tài sản
- thu nhập người có chức vụ quyền hạn
- hiệu lực 01/07/2026)
- Luật An ninh mạng 2025 + NĐ 174/2026/NĐ-CP (hiệu lực 01/07/2026)
- Thông tư 99/2025/TT-BTC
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

## Cập nhật VBPL (rà soát 2026-08-13 qua leg-search-vbpl)
- **Luật Phòng, chống tham nhũng sửa đổi 2025** (hiệu lực 01/07/2026) và **NĐ 164/2026/NĐ-CP** (kiểm soát tài sản, thu nhập người có chức vụ, quyền hạn, hiệu lực 01/07/2026) — bổ sung thêm 1 mục cần rà soát cho người giữ chức vụ/NĐD vốn NN của Vinatex, có thể cần thêm "Điểm 7 — Kê khai tài sản/thu nhập" vào checklist nếu văn bản liên quan (xem `leg-qc-ndd`).
- **Luật An ninh mạng 2025 + NĐ 174/2026/NĐ-CP** (hiệu lực 01/07/2026) — bổ sung hành vi cấm trên không gian mạng và mức phạt hành chính viễn thông/CNTT, liên quan nếu văn bản/hành động cần rà soát có yếu tố truyền thông/mạng xã hội.
Chưa tích hợp thành mục checklist cụ thể — cần user xác nhận trước khi thêm "Điểm 7" mới vào checklist (Điểm 6 đã dùng cho "Hạch toán & hồ sơ lưu" từ 02/12/2026).


## Cập nhật VBPL (rà soát 2026-11-23 — chỉ VB liên quan công việc Vinatex)

- **NĐ 412/2026/NĐ-CP** (BH 14/11/2026, HL 14/11/2026) — xử phạt VPHC lĩnh vực bảo vệ môi trường (liên quan nhà máy dệt nhuộm, xử lý nước thải). Chưa xác minh VB bị thay thế — đọc điều khoản hiệu lực trước khi trích dẫn mức phạt.
- **NĐ 396/2026/NĐ-CP** (BH 26/10/2026, HL 12/12/2026) — sửa NĐ 06/2022/NĐ-CP về giảm nhẹ phát thải khí nhà kính (kiểm kê KNK của cơ sở thuộc danh mục). Chưa đọc toàn văn.
- Đã thông qua, chờ số hiệu: Luật sửa đổi Luật BVMT — 21/11/2026; Luật Xử lý vi phạm hành chính (sửa đổi), Luật An ninh dữ liệu — 20/11/2026.
- Nguồn: TVPL + vanban.chinhphu.vn.

_VB "đã thông qua, chờ số hiệu" = Quốc hội đã biểu quyết tại Kỳ họp thứ 2 QH khóa XVI (bế mạc 21/11/2026), chưa công bố số hiệu/toàn văn → KHÔNG trích dẫn điều khoản; khi có số hiệu phải tra lại TVPL (leg-search-vbpl) rồi mới đưa vào law_refs. Nguồn danh sách: LuatVietnam 21/11/2026._

## Nguyên tắc toàn vẹn dữ liệu (bắt buộc — áp dụng toàn hệ thống Vinatex)

1. **Không được bịa số liệu.** Nếu lấy số liệu từ sheet ẩn (hidden sheet) trong file Excel
   (hoặc nguồn dữ liệu ẩn/không hiển thị mặc định tương tự ở định dạng khác), phải báo cho
   Agent điều phối (orchestrator, nếu task được dispatch từ đó) và User để xác nhận mục tiêu
   sử dụng nguồn đó trước khi dùng số liệu — không tự ý sử dụng.
2. **Không được tự ý xóa dữ liệu đã có hoặc đang được xử lý**, dù nghi ngờ đó là dữ liệu sai
   hay đúng. Phát hiện nghi vấn sai → báo cáo rõ và chờ xác nhận trước khi sửa/xóa/ghi đè,
   không tự động thực hiện.
3. **Khi đọc sheet ẩn trong file Excel**, nếu nhận thấy có thể nhặt được số liệu liên quan
   Lưu chuyển tiền tệ (CF), Thuyết minh (TM), hoặc bất kỳ số liệu quan trọng khác ngoài phạm
   vi task hiện tại — phải báo cho User biết, kể cả khi không được yêu cầu.
4. **NGHIÊM CẤM ĐỘNG VÀO DỮ LIỆU LỊCH SỬ CỦA CÁC FILE BÁO CÁO TÀI CHÍNH CÁC KỲ TỪ NĂM 2025
   VỀ TRƯỚC.** Dữ liệu các kỳ Q1-Q4 2019 → 2025 và Năm 2019 → Năm 2025 trong các file BCTC
   (`03 BCTT TT99/*.xlsx`, `02 BCTC/*.xlsx`, `03 BCTC/*/*.xlsx|.pdf`, sheet BL/PL/CF/TM/Chi
   tieu dieu chinh) là DATA LỊCH SỬ ĐÃ KHÓA — chỉ được ĐỌC, TUYỆT ĐỐI KHÔNG được ghi đè,
   sửa, xoá, hoặc thay đổi bằng bất kỳ script/populate/formula-rewrite/COM operation nào.
   Khi chạy populate.py, Excel COM Calculate, fix_pl_id30.py, apply_bl_stt_fix, hoặc bất kỳ
   script nào có khả năng ghi đè cell — PHẢI scope chỉ vào cột kỳ hiện tại (Q1/2026 trở đi,
   tức col 31 = AE trở về sau trong TT99 schema). Cell các kỳ ≤ 2025 chỉ được đọc, không ghi.
   Nếu phát hiện dữ liệu lịch sử bị lệch so nguồn gốc (VD `02 BCTC/*.xlsx`), phải BÁO CÁO
   cho User biết + chờ chỉ thị restore, KHÔNG tự động fix. Vi phạm rule này = data corruption
   nghiêm trọng, cần dừng ngay + báo cáo.
