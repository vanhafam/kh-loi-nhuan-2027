---
name: leg-tu-caithien
description: "Cơ chế tự cải thiện liên tục cho các agent pháp lý — thu thập phản hồi từ LEG-CRITIC và người dùng, phát hiện VBPL hết hiệu lực, nhận diện pattern lỗi, đề xuất cập nhật skill files."
metadata:
  agents: ["LEG-ROUTER", "LEG-SEARCH", "LEG-GOVN", "LEG-DRAFT", "LEG-CONTRACT", "LEG-CAPITAL", "LEG-COMPLY", "LEG-CRITIC"]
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
