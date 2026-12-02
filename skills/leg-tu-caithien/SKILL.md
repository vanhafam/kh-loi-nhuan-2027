---
name: leg-tu-caithien
description: Cơ chế tự cải thiện liên tục cho các agent pháp lý — thu thập phản hồi từ LEG-CRITIC và người dùng, phát hiện VBPL hết hiệu lực, nhận diện pattern lỗi, đề xuất cập nhật skill files.
agents:
- LEG-ROUTER
- LEG-SEARCH
- LEG-GOVN
- LEG-DRAFT
- LEG-CONTRACT
- LEG-CAPITAL
- LEG-COMPLY
- LEG-CRITIC
law_refs: []
---

# leg-tu-caithien — Tự Cải Thiện Liên Tục

## Improvement Log
Path: `_workspace_legal\improvement_log.md` (tạo nếu chưa có)

Entry: `[Date] | Agent | Nguồn | Skill | Vấn đề | Bài học | Pattern [N/3] | Trạng thái`

## CƠ CHẾ 1 — CRITIC Feedback Loop
Kích hoạt: LEG-CRITIC trả [CẦN SỬA] / [DỪNG].
- Trích lỗi từ Phần A → phân loại root cause → ghi log → kiểm tra pattern ≥3 → kích hoạt Cơ chế 5
- Sửa output và ghi chú `[Đã sửa theo CRITIC #N]`

**Root cause codes:** RC-01 VB hết hiệu lực · RC-02 sai thẩm quyền · RC-03 thiếu điều khoản bắt buộc · RC-04 kết luận tuyệt đối khi mơ hồ · RC-05 bỏ sót bên liên quan · RC-06 thiếu CBTT · RC-07 thiếu cấu trúc văn bản · RC-08 sai/thiếu căn cứ kế toán (dẫn TT 200 thay TT 99, sai TK, thiếu hồ sơ lưu)

## CƠ CHẾ 2 — User Correction Capture
Kích hoạt: user nói "sai rồi", "không đúng", "thực ra là..."
- Xác nhận với user → ghi log (output cũ / mới / lý do) → phân biệt systemic vs exception
- Systemic → pattern count +1; Exception → tag `[EXCEPTION]`
- Ưu tiên cao: thực tiễn NQ 05/2023 tại VGT, đặc thù TNHH MTV / CTCP chi phối / CTCP liên kết

## CƠ CHẾ 3 — Law Refresh Trigger
Kích hoạt: LEG-SEARCH báo hết hiệu lực / VB > 3 năm chưa xác minh / user thông báo VB mới.
- Quét skill files có law_refs chứa VB cũ → ghi Law Refresh Alert → đề xuất update cho user
- VB ưu tiên xác minh định kỳ: NQ 05/XXXX · TT 96/2020/TT-BTC · BLLĐ 2019 · NĐ 155/2020 · TT 99/2025/TT-BTC · TT 133/2016 (sửa đổi TT 46/2025)
- **Law Refresh 2026 (đã ghi nhận):** TT 200/2014 → thay bằng TT 99/2025 từ 01/01/2026. Quét mọi skill/quy chế còn dẫn TT 200 → đề xuất cập nhật. Sổ tay định khoản 2026 lưu tại `fin-lap-bctc-tt99/references/so-tay-dinh-khoan-2026.md`.

## CƠ CHẾ 4 — Confidence Signaling
Gắn cờ khi VB chưa xác minh / ≥2 hướng diễn giải / thẩm quyền SCIC không có text QĐ 62/2023:
- `[UNCERTAINTY: LOW]` sai < 10% — ghi chú nhỏ
- `[UNCERTAINTY: MEDIUM]` sai 10-30% — đề xuất gọi LEG-SEARCH
- `[UNCERTAINTY: HIGH]` sai > 30% — BẮT BUỘC gọi LEG-CRITIC; thông báo user xác nhận ngoài

## CƠ CHẾ 5 — Skill Update Proposal
Kích hoạt: pattern count cùng root cause ≥3.
- Tổng hợp pattern → trình bày cho user (skill / lỗi / thay đổi đề xuất) → chờ xác nhận
- Sau xác nhận → dùng Edit tool cập nhật skill file → ghi log resolved

## Quy tắc
- KHÔNG tự sửa skill files khi chưa có xác nhận user
- KHÔNG ghi PII vào improvement log
- Ưu tiên corrections từ pháp chế Vinatex
- Improvement log là nội bộ VGT — không chia sẻ ra ngoài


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
