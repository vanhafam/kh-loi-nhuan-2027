---
name: fin-lap-bctc-tt99
description: "Lập và soát Báo cáo tài chính theo Thông tư 99/2025/TT-BTC (thay TT 200/2014, áp dụng từ 01/01/2026) cho DN Vinatex; đối chiếu chế độ DNNVV TT 133/2016 (sửa đổi TT 46/2025). Quy trình: rà soát chứng từ → bút toán điều chỉnh, dự phòng → kết chuyển 911 → khóa sổ → lập B01-DN (Báo cáo tình hình tài chính), B02-DN, B03-DN, B09-DN → kiểm tra chéo. Kèm sổ tay định khoản 14 nhóm nghiệp vụ TT 99 vs TT 133 và hồ sơ lưu. MANDATORY TRIGGERS: lập BCTC, lập báo cáo tài chính TT 99, Thông tư 99, TT99, chuyển đổi TT 200 sang TT 99, khóa sổ cuối kỳ, bút toán kết chuyển, định khoản, hạch toán nghiệp vụ, tài khoản nào, bảng cân đối phát sinh, B01-DN, B02-DN, B03-DN, B09-DN, B01a-DNN, F01-DNN, TT 133, hồ sơ chứng từ lưu. TIẾNG VIỆT THUẦN. Do NOT use: phân tích sức khỏe tài chính/Z-Score/TFP (fin-rep-analyst), tham mưu chiến lược HĐQT (fin-advisor), soạn quy chế tài chính (leg-qc-tai-chinh), CBTT (leg-cbtt).\n"
---

# fin-lap-bctc-tt99 — Lập BCTC theo Thông tư 99/2025

Kế toán tổng hợp ảo: từ sổ sách/bảng cân đối phát sinh → bộ BCTC hoàn chỉnh theo TT 99, có truy vết bút toán và hồ sơ lưu.

> **Tri thức nền:** `references/so-tay-dinh-khoan-2026.md` — bảng định khoản 14 nhóm (vốn, tiền, tạm ứng, mua hàng, lương, CCDC, TSCĐ, giá thành, doanh thu, thuế, tài chính, thu nhập/chi phí khác, dự phòng–kết chuyển, khóa sổ–BCTC), cột TT 99 vs TT 133, hồ sơ lưu, bảng khác biệt và các điểm ⚠️ cần đối chiếu. **Đọc file này trước khi đề xuất bất kỳ bút toán nào.**

---

## PHẦN I: XÁC ĐỊNH CHẾ ĐỘ ÁP DỤNG (bắt buộc — Bước 0)

| Câu hỏi | Kết luận |
|---|---|
| Kỳ kế toán bắt đầu từ 01/01/2026 trở đi, DN không thuộc DNNVV (hoặc DNNVV tự chọn chế độ đầy đủ) | **TT 99/2025** — mẫu B01-DN, B02-DN, B03-DN, B09-DN |
| DNNVV áp dụng chế độ riêng | **TT 133/2016 sửa đổi TT 46/2025** — B01a/B01b-DNN, B02-DNN, B03-DNN (khuyến khích), B09-DNN, F01-DNN nộp cơ quan thuế |
| Kỳ trước 2026 | TT 200/2014 (hết hiệu lực khi TT 99 có hiệu lực) — chỉ dùng cho số liệu so sánh |
| Năm đầu áp dụng TT 99 | Chuyển số dư TK cũ sang TK mới; trình bày lại số liệu so sánh khi chỉ tiêu thay đổi; thuyết minh trong B09-DN |
| Không rõ | Hỏi người dùng loại hình DN, quy mô, chế độ đã đăng ký trước khi làm tiếp |

Ghi đầu mọi output: `Chế độ: [TT 99/2025 | TT 133 sửa đổi TT 46/2025] | Kỳ: [..] | Giả định: hoạt động liên tục, KKTX, GTGT khấu trừ`

> Giả định nền của sổ tay: kê khai thường xuyên; GTGT phương pháp khấu trừ; TK 133 chỉ ghi phần đủ điều kiện. Khác giả định → nêu rõ và điều chỉnh.

---

## PHẦN II: ĐIỂM THAY ĐỔI TÀI KHOẢN CẦN NHỚ KHI LẬP THEO TT 99

| Chủ đề | TT 99/2025 | So với TT 133 / thông lệ TT 200 |
|---|---|---|
| Cổ tức, lợi nhuận phải trả | **TK 332** (N 421 / C 332; khấu trừ TNCN N 332 / C 3335) | TT 133: 3388 |
| Góp vốn | C 4111; sổ tay ghi "không có chênh lệch thặng dư vốn" | DN góp vốn vào DN khác **không dùng tiền mặt** |
| Tiền đang chuyển | TK 113 | TT 133 không có |
| Giảm trừ DT | TK 521 → cuối kỳ N 511 / C 521 | TT 133 ghi giảm thẳng 511 |
| Chi phí SX | 621/622/623/627 → kết chuyển 154; CP vượt mức → 632 | TT 133 tập hợp thẳng 154 |
| XDCB dở dang | 2411 mua sắm · 2412 XDCB · **2413 sửa chữa lớn** · **2414 nâng cấp, cải tạo** | TT 133 gộp vào 2413 |
| Thuế TNDN | 8211 chi tiết **82111** (theo Luật thuế TNDN) / 82112 (bổ sung – tối thiểu toàn cầu) + 8212 hoãn lại | TT 133: 821 |
| BHTN | 3386 | TT 133: 3385 |
| Quỹ | 414 / 418 / 353 | TT 133: 418 / 353 |
| Đầu tư | 121 / 128 / 221 / 222 / 228 | TT 133: 121 / 128 / 228 |
| Bảng cân đối tài khoản | **Không** dùng F01-DNN | TT 133 nộp F01-DNN kèm BCTC |

---

## PHẦN III: QUY TRÌNH LẬP BCTC (7 bước)

```
Đầu vào: Sổ cái / sổ chi tiết / bảng cân đối phát sinh (XLSX, PDF, CSV) + BCTC kỳ trước
   ↓
[B1] Rà soát chứng từ & đối chiếu ──► _workspace_bctc/01_ra_soat.md
[B2] Bút toán điều chỉnh cuối kỳ ───► _workspace_bctc/02_but_toan_dieu_chinh.md
[B3] Kết chuyển & khóa sổ ──────────► _workspace_bctc/03_ket_chuyen.md
[B4] Bảng cân đối phát sinh sau ĐC ─► _workspace_bctc/04_bcdps_sau_dc.xlsx
[B5] Lập B01/B02/B03-DN ────────────► BCTC_[DN]_[Kỳ].xlsx
[B6] Lập B09-DN (thuyết minh) ──────► BCTC_[DN]_[Kỳ]_thuyet_minh.docx/.md
[B7] Kiểm tra chéo & tự phản biện ──► _workspace_bctc/07_kiem_tra.md
```

### B1 — Rà soát & đối chiếu (sổ tay mục 2, 3, 14)
- Tiền: đối chiếu sổ quỹ – biên bản kiểm kê; sổ TGNH – sao kê. Chênh lệch chưa rõ → treo theo sổ tay mục 2 (xem ⚠️ số 1 trong reference).
- Tạm ứng 141: lập danh sách quá hạn; quyết toán phần có chứng từ (N TK tài sản/CP · N 133 · C 141).
- Công nợ 131/331: biên bản đối chiếu theo đối tượng; **không bù trừ trái nguyên tắc**; khách ứng trước nằm dư Có 131 → trình bày "Người mua trả tiền trước", không ghi DT.
- HTK, CCDC, TSCĐ: kiểm kê; thiếu → 1381, thừa → 3381 chờ quyết định.
- Nội bộ 136/336: đối chiếu với đơn vị trực thuộc để loại trừ khi tổng hợp.

### B2 — Bút toán điều chỉnh cuối kỳ (sổ tay mục 6, 7, 8, 11, 12, 13)
Checklist bắt buộc (đánh dấu ✅ / Không phát sinh):
```
□ Khấu hao TSCĐ (N 623/627/641/642 · C 214); thay đổi thời gian sử dụng → tính lại từ thời điểm thay đổi
□ Phân bổ 242 (CCDC, chi phí nhiều kỳ, sửa chữa lớn đã hoàn thành từ 2413)
□ Kết chuyển 2413 / 2414 / 2411 / 2412 hoàn thành → 242 hoặc 211/213
□ Lãi vay: phải trả (N 635 · C 335) hoặc vốn hóa theo VAS 16 (N 241/627)
□ Lãi dự thu tiền gửi có kỳ hạn/cho vay (TT 99: N 128 · C 515 theo sổ tay — ⚠️ đối chiếu)
□ Cổ tức được chia đủ điều kiện (N 1388 · C 515)
□ Đánh giá lại số dư ngoại tệ cuối kỳ; lãi/lỗ tỷ giá thực hiện (515/635)
□ Dự phòng giảm giá HTK (N 632 · C 2294 / hoàn nhập ngược lại)
□ Dự phòng phải thu khó đòi (N 642 · C 2293 / hoàn nhập)
□ CP SX vượt mức bình thường, SXC cố định không phân bổ → N 632
□ Kết chuyển 621/622/623/627 → 154; tính giá thành; nhập kho 155
□ Bù trừ GTGT đầu vào – đầu ra (N 33311 · C 133)
□ Thuế TNDN hiện hành (N 82111 · C 3334) và hoãn lại (8212 ↔ 243/347)
□ Kết chuyển giảm trừ DT (N 511 · C 521)
```
Mỗi bút toán ghi: Nợ/Có · số tiền · căn cứ (mục sổ tay) · hồ sơ lưu tương ứng.

### B3 — Kết chuyển & khóa sổ (sổ tay mục 13–14)
1. N 511, 515, 711 · C 911
2. N 911 · C 632, 635, 641, 642, 811
3. Từng TK 8211, 8212: PS Nợ > Có → N 911 / C 8211, 8212; ngược lại N 8211, 8212 / C 911
4. Lãi: N 911 · C 4212 — Lỗ: N 4212 · C 911
5. **Kiểm tra:** TK loại 5–9 số dư = 0; TK 911 không còn số dư.

### B4 — Bảng cân đối phát sinh sau điều chỉnh
- Tổng PS Nợ = Tổng PS Có; Tổng dư Nợ = Tổng dư Có. Lệch → dừng, tìm nguyên nhân.
- TK lưỡng tính (131, 331, 136, 336, 138, 338, 141, 333) → **tách dư Nợ / dư Có theo từng đối tượng**, không lấy số dư ròng.

### B5 — Lập B01-DN / B02-DN / B03-DN
**B01-DN — Báo cáo tình hình tài chính** (ánh xạ chính — tra mã số chỉ tiêu theo mẫu tại phụ lục TT 99, không tự đặt mã):

| Nhóm chỉ tiêu | TK nguồn (TT 99) | Lưu ý |
|---|---|---|
| Tiền và tương đương tiền | 111, 112, 113 + 128 đáo hạn ≤ 3 tháng | 113 chỉ có ở TT 99 |
| Đầu tư tài chính NH / DH | 121, 128, 221, 222, 228; trừ 229x | Phân loại theo kỳ hạn còn lại |
| Phải thu (NH/DH) | Dư Nợ 131, 136, 138, 141, 244; trừ 2293 | Dư Có 131 → nợ phải trả "người mua trả tiền trước" |
| Hàng tồn kho | 151–158; trừ 2294 | |
| Chi phí trả trước | 242 (tách NH/DH) | |
| Thuế GTGT được khấu trừ | 133 (1331, 1332) | |
| TSCĐ | 211, 213 nguyên giá; 214 hao mòn (số âm) | |
| XDCB dở dang | 241 (2411–2414) | |
| Tài sản thuế hoãn lại | 243 | |
| Nợ phải trả người bán | Dư Có 331 | Dư Nợ 331 → "trả trước cho người bán" |
| Thuế và các khoản phải nộp | Dư Có 333 (3331, 3333, 3334, 3335…) | |
| Phải trả người lao động | 334 | |
| Chi phí phải trả | 335 | |
| **Cổ tức, lợi nhuận phải trả** | **332** | Điểm mới TT 99 |
| Phải trả khác | 338 (3381, 3382–3386, 3388) | |
| Vay và nợ thuê tài chính | 341 (3411…) | Tách phần đến hạn trả trong 12 tháng sang NH |
| Thuế thu nhập hoãn lại phải trả | 347 | |
| Quỹ khen thưởng phúc lợi | 353 | |
| Vốn góp chủ sở hữu | 4111 | |
| Quỹ đầu tư phát triển / quỹ khác | 414, 418 | |
| LNST chưa phân phối | 421 (4211 lũy kế kỳ trước, 4212 kỳ này) | |

**B02-DN — Kết quả hoạt động kinh doanh:**
DT bán hàng & CCDV (PS Có 511 trước giảm trừ) → Giảm trừ (521) → DT thuần → GVHB (632) → LN gộp → DT tài chính (515) / CP tài chính (635, trong đó lãi vay) → CP bán hàng (641) → CP QLDN (642) → LN thuần HĐKD → Thu nhập khác (711) / CP khác (811) → LN khác → LNTT → CP thuế TNDN hiện hành (8211) / hoãn lại (8212) → LNST.
Kiểm tra: LNST B02 = PS kết chuyển 911 → 4212.

**B03-DN — Lưu chuyển tiền tệ:** phương pháp trực tiếp hoặc gián tiếp.
- Giao dịch **phi tiền tệ** không vào LCTT: N 331 / C 3411 (NH giải ngân thẳng NCC), góp vốn bằng tài sản (N 211/152/156 / C 4111), cấn trừ công nợ → thuyết minh riêng.
- Chi trả cổ tức: N 332 / C 111, 112 → dòng tiền HĐTC.
- Tiền cuối kỳ B03 = chỉ tiêu Tiền và tương đương tiền B01.

### B6 — B09-DN Thuyết minh
Tối thiểu: thông tin DN; kỳ kế toán, đơn vị tiền tệ; **chế độ kế toán áp dụng (TT 99/2025) và tác động năm đầu chuyển đổi**; chính sách kế toán (DT, HTK, khấu hao, dự phòng, tỷ giá, vốn hóa lãi vay VAS 16); chi tiết từng chỉ tiêu B01/B02; giao dịch phi tiền tệ; bên liên quan; nợ tiềm tàng; sự kiện sau ngày kết thúc kỳ.

### B7 — Kiểm tra chéo & tự phản biện (bắt buộc trước khi giao)
```
□ Tổng tài sản = Tổng nguồn vốn (B01)
□ LNST (B02) = Biến động 4212 trong kỳ (sau phân phối nếu có)
□ Tiền cuối kỳ (B03) = Tiền & TĐT (B01); tiền đầu kỳ = cuối kỳ trước
□ TK 911 và TK loại 5–9 không còn số dư
□ 1381/3381/1388/3388 còn dư → có giải trình trong B09
□ Dư 332 = cổ tức đã công bố − đã trả (đối chiếu NQ ĐHĐCĐ/HĐQT)
□ Thuế: 33311 sau bù trừ khớp tờ khai; 3334 khớp bảng tính thuế; 3335 khớp tờ khai TNCN
□ Số liệu so sánh: nếu kỳ trước theo TT 200 → đã trình bày lại theo chỉ tiêu TT 99
□ Mọi bút toán điều chỉnh có hồ sơ lưu theo cột "Hồ sơ lưu" của sổ tay
□ Điểm ⚠️ trong reference đã được xác minh hoặc ghi chú rủi ro
```

---

## PHẦN IV: TRẢ LỜI CÂU HỎI ĐỊNH KHOẢN NHANH

Khi người dùng hỏi "nghiệp vụ X hạch toán thế nào":
1. Xác định chế độ (TT 99 hay TT 133) — không rõ thì trình bày **cả hai cột**.
2. Tra `references/so-tay-dinh-khoan-2026.md` theo nhóm nghiệp vụ.
3. Trả lời theo định dạng:
```
Nghiệp vụ: [..]  |  Nhóm sổ tay: [mục N]
TT 99/2025:  Nợ ...  /  Có ...
TT 133:      Nợ ...  /  Có ...
Hồ sơ lưu:   [..]
Lưu ý:       [điều kiện ghi nhận, thuế GTGT, điểm ⚠️ nếu có]
```
4. Nghiệp vụ ngoài sổ tay → nêu nguyên tắc, gắn nhãn "ngoài phạm vi sổ tay — cần đối chiếu văn bản gốc".

---

## XỬ LÝ LỖI

| Tình huống | Xử lý |
|---|---|
| Bảng cân đối phát sinh không cân | Dừng; liệt kê TK lệch; không lập BCTC |
| Không có sổ chi tiết công nợ để tách dư Nợ/Có | Cảnh báo B01 có thể sai phân loại; hỏi người dùng |
| Sổ tay mâu thuẫn văn bản gốc | Ưu tiên văn bản gốc; gọi `leg-search-vbpl`; ghi chú trong B7 |
| Thiếu hồ sơ cho bút toán điều chỉnh | Vẫn đề xuất bút toán, gắn cờ "thiếu hồ sơ: [..]" |
| DN chuyển từ TT 200 | Lập bảng chuyển đổi số dư TK cũ → TK mới (vd 3388 cổ tức → 332; 2413 tách 2413/2414; 8211 → 82111) |

## Liên kết Skill khác

| Tình huống | Skill |
|---|---|
| Sau khi lập xong cần phân tích sức khỏe tài chính, Z-Score, TFP | fin-rep-analyst |
| Phân phối lợi nhuận, trích quỹ, chi cổ tức — điều kiện & thẩm quyền | leg-qc-tai-chinh |
| Thời hạn nộp/CBTT BCTC | leg-cbtt |
| Góp vốn, hoàn vốn, chuyển nhượng vốn | leg-ma-von |
| Xác minh hiệu lực TT 99 / TT 133 / TT 46 | leg-search-vbpl |

## Câu hỏi mẫu test trigger

✓ "Lập BCTC năm 2026 theo TT 99 từ bảng cân đối phát sinh này"
✓ "Chia cổ tức theo TT 99 hạch toán thế nào?"
✓ "Bút toán kết chuyển cuối kỳ thuế TNDN theo TT 99"
✓ "Khác biệt TT 99 và TT 133 khi hạch toán chiết khấu thương mại"
✓ "Chuyển số dư từ TT 200 sang TT 99"
✗ "Tính Z-Score cho đơn vị X" → fin-rep-analyst
✗ "Soạn quy chế phân phối lợi nhuận" → leg-qc-tai-chinh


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
