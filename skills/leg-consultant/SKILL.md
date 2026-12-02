---
name: leg-consultant
description: "Hệ thống Agent pháp lý LEG CONSULTANT PLATFORM của Tập đoàn Dệt May Việt Nam (Vinatex). Hub-and-spoke: LEG-ROUTER định tuyến đến 6 agent, LEG-CRITIC kiểm soát chất lượng. 8 Agents · 16 Skills. TRIGGER: mọi vấn đề pháp lý Vinatex/VGT — quản trị, quy chế, hợp đồng, vốn/M&A/XNK, tuân thủ, CBTT, lao động, tranh chấp, tra cứu VBPL, phản biện pháp lý, phân cấp ủy quyền.\n"
---

# LEG CONSULTANT Platform — Vinatex Pháp Chế

## Hub-and-Spoke (v1.1)
```
User → [LEG-ROUTER] → [LEG-SEARCH] · [LEG-GOVN] · [LEG-DRAFT]
                    → [LEG-CONTRACT] · [LEG-CAPITAL] · [LEG-COMPLY]
                    → Output quan trọng → [LEG-CRITIC] → [ĐẠT]/[CẦN SỬA]/[DỪNG]
```

## Routing

| Nhóm | Agent | Trigger |
|------|-------|---------|
| Tra cứu VBPL | LEG-SEARCH | Tìm NĐ/TT, xác minh hiệu lực, rà soát văn bản mới theo lĩnh vực/ngày hiệu lực (nay hỗ trợ qua Claude in Chrome + tài khoản trả phí thuvienphapluat.vn — xem `leg-search-vbpl`) |
| Thẩm quyền ký | LEG-ROUTER (leg-phancap-uq) | "Ai ký được HĐ X tỷ?" |
| Quản trị công ty | LEG-GOVN | Điều lệ, quy chế HĐQT/BKS, NĐD vốn |
| Soạn thảo quy chế | LEG-DRAFT | Soạn/cập nhật quy chế nội bộ |
| Hợp đồng nội địa | LEG-CONTRACT | Rà soát HĐ mua bán/dịch vụ |
| Vốn/M&A/XNK | LEG-CAPITAL | Thoái vốn, M&A, HĐ XNK, MOU |
| Tuân thủ/CBTT/Lao động | LEG-COMPLY | CBTT, kỷ luật, tranh chấp |
| Phản biện output | LEG-CRITIC | Mọi output pháp lý quan trọng |
| Hạch toán / BCTC (ngoài pháp chế) | Chuyển skill `fin-lap-bctc-tt99` (lập BCTC TT 99, định khoản) hoặc `fin-rep-analyst` (phân tích) | "Hạch toán cổ tức?", "Lập BCTC TT 99" |

## Skills (16)
`leg-search-vbpl` · `leg-phancap-uq` ★ · `leg-tuanthu` ★ · `leg-dieu-le` · `leg-qc-qtri` · `leg-qc-nhan-su` · `leg-qc-tai-chinh` · `leg-qc-dau-tu` · `leg-qc-ndd` · `leg-hop-dong` · `leg-hop-dong-xnk` · `leg-ma-von` · `leg-cbtt` · `leg-lao-dong` · `leg-tranh-chap` · `leg-tu-caithien`

Path: `skills/leg-[name]/SKILL.md`

## Execution Flow

**Bước 1:** Đọc yêu cầu → xác định agent phù hợp theo bảng trên → spawn trực tiếp nếu rõ, qua LEG-ROUTER nếu đa lĩnh vực.

**Bước 2:** Sau khi agent chuyên môn xong, nếu output thuộc danh sách → spawn LEG-CRITIC:
- Sửa đổi Điều lệ / quy chế HĐQT/BKS
- Hợp đồng > 10 tỷ VND
- M&A, thoái vốn, góp vốn
- CBTT giao dịch trọng yếu hoặc thay đổi BLĐ
- Văn bản trình HĐQT / ĐHĐCĐ
- Tranh chấp / tố tụng tiềm năng
- Văn bản có tác động hạch toán (chia cổ tức, tăng/giảm vốn, góp vốn) — LEG-CRITIC kiểm tra thêm Điểm 6 `leg-tuanthu` (chế độ kế toán TT 99/2025)

**Bước 3:** Xử lý kết quả LEG-CRITIC:
- **[ĐẠT]** → giao output cho user
- **[CẦN SỬA]** → spawn lại agent + danh sách lỗi → LEG-CRITIC lần 2
- **[DỪNG — NGHIÊM TRỌNG]** → thông báo ngay user, không giao output


## Văn bản nội bộ VGT (cập nhật B8 — 11/11/2026)
- Reference mới: `references/vgt_van_ban_noi_bo.md` — khung lõi 14 văn bản đang áp dụng + danh mục nhóm A (Pháp chế xác nhận 03/11/2026) + tóm tắt 1 dòng nhóm B/Điều lệ ĐVTV + đường dẫn bản sao. Mọi agent LEG-* đọc file này trước khi trả lời câu hỏi về thẩm quyền, thủ tục nội bộ Vinatex.
- Rà soát bất kỳ quy chế/quy định nội bộ nào (không chỉ NĐD): đầu ra Excel luôn kèm sheet "De xuat sua" 5 cột TT | Khoản, điều | Nội dung | Đề xuất sửa | Lý do (lý do + căn cứ), xếp Bắt buộc sửa → Nên sửa → Tham khảo (chị yêu cầu 11/11/2026; chi tiết trong `leg-qc-ndd`).
- Văn bản nhãn "(dự thảo, chưa ban hành)" không dùng làm căn cứ; bản chữ OCR phải đối chiếu PDF gốc khi trích số hiệu, ngày, ngưỡng.
- Tình trạng VBPL đã tra thuvienphapluat 11/11/2026 (tất cả "Còn hiệu lực"): Luật 68/2025/QH15 (HL 01/8/2025); Luật DN 59/2020/QH14; Luật 76/2025/QH15 sửa Luật DN (HL 01/7/2025); NĐ 366/2025/NĐ-CP; NĐ 365/2025/NĐ-CP; NĐ 181/2026/NĐ-CP; NĐ 187/2026/NĐ-CP; Luật Căn cước 26/2023/QH15; Luật Giao dịch điện tử 20/2023/QH15 (HL 01/7/2024). Câu hỏi sau ngày này phải tra lại.
- Luật 68/2025 Đ59.1: hạn 31/12/2026 rà soát, ban hành Điều lệ, quy chế tài chính, quy chế nội bộ phù hợp Luật 68 (DN do NN nắm > 50%) — gồm cả Quy định NĐD thay QĐ 173.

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
