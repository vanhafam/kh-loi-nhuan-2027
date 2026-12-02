---
name: fin-rep-analyst
description: "Phân tích Tài chính Vinatex – Analyst TCKT/cấp trung. Pipeline 4 tầng: (1) BCTC + Z-Score RAW/ADJUSTED (3 khoản) + TFP Solow Residual, (2) Thuyết minh BCTC 10 mục, (3) Rủi ro 5 loại, (4) Báo cáo điều hành tiếng Việt. MANDATORY TRIGGERS: phân tích BCTC, sức khoẻ tài chính, Health Check, Z-Score, Altman, VLĐ, DIO DSO DPO CCC, 48 KPI, DuPont, ROE ROA ROIC, EBITDA margin, FCF, TFP, Solow Residual, thuyết minh BCTC, hàng tồn kho, phải thu phải trả, rủi ro tỷ giá, bên liên quan, báo cáo điều hành tiếng Việt, định khoản TT 99/2025, TT 133, đọc số dư TK để soát BCTC. Trigger khi upload BCTC + \"phân tích giúp\". Tự phản biện 4 lớp (nhất quán BCTC + hợp lý chỉ tiêu + nguồn dẫn + nghi ngờ). TIẾNG VIỆT THUẦN. Do NOT use: phân cấp UQ (leg-phancap-uq), compliance (leg-tuanthu), DMRR (rmg-qtrr), tham mưu HĐQT (fin-advisor).\n"
---

# Fin-Rep-Analyst — Bộ Phân Tích Báo Cáo Tài Chính Vinatex

Hệ thống phân tích BCTC 4 tầng tuần tự: số liệu thô → thuyết minh → rủi ro → báo cáo điều hành tiếng Việt.

---

## PHẦN I: NGUYÊN TẮC NGUỒN DỮ LIỆU (bắt buộc — áp dụng trước mọi tính toán)

### Nguyên tắc 1 — Nguồn dữ liệu Z-Score

| Tình huống | Hành động |
|---|---|
| Có cả BCTC hợp nhất VÀ BCTC riêng | Tính Z-Score hai lần: **Z_HN** (hợp nhất) và **Z_R** (riêng). Nếu \|Z_HN − Z_R\| > 0,5 → cờ ⚠️ "Phân kỳ trọng yếu". Kết luận chính dùng Z_HN; Z_R là bổ sung. |
| Chỉ có BCTC hợp nhất | Chỉ tính Z_HN; ghi chú: "Không có BCTC riêng — Z-Score chỉ phản ánh cấp tập đoàn" |
| Chỉ có BCTC riêng | Chỉ tính Z_R; cờ: "Thiếu BCTC hợp nhất — Z-Score riêng có thể không phản ánh đầy đủ rủi ro" |

### Nguyên tắc 2 — Nguồn dữ liệu TFP

**LUÔN dùng BCTC riêng (công ty mẹ) — không ngoại lệ.**

| Tình huống | Hành động |
|---|---|
| Có cả hai BCTC | Dùng BCTC riêng; bỏ qua hợp nhất cho TFP |
| Chỉ có BCTC hợp nhất | KHÔNG tính TFP; ghi: "TFP không thể tính — số liệu hợp nhất bao gồm công ty con, làm méo hệ số vốn và lao động" |
| Chỉ có BCTC riêng | Tính TFP bình thường |

### Danh sách kiểm tra nguồn (chạy tự động khi nạp file)

```
□ Tiêu đề báo cáo: "hợp nhất" / "consolidated" / "riêng" / "công ty mẹ" / "separate"
□ Ý kiến kiểm toán: thường ghi rõ loại báo cáo
□ Phần VCSH: hợp nhất có "lợi ích cổ đông không kiểm soát (NCI)" — riêng thì không
□ Không rõ → hỏi người dùng xác nhận trước khi tiếp tục
```

**Tiêu đề bắt buộc ở đầu mỗi báo cáo phân tích:**
```
Nguồn dữ liệu: Z-Score [HN / Riêng / Cả hai] | TFP [Riêng — năm X / Không tính — thiếu BCTC riêng]
```

---

## PHẦN II: LUỒNG CÔNG VIỆC PIPELINE

```
Đầu vào (PDF / TXT / XLSX / OCR)
         ↓
[Tầng 1] Phân tích BCTC ──────────────────► _workspace/01_financial_analysis.md
         ↓ (đọc thêm file OCR gốc)
[Tầng 2] Phân tích Thuyết minh ───────────► _workspace/02b_notes_analysis.md
         ↓ (đọc 01 + 02b)
[Tầng 3] Nhận diện Rủi ro ────────────────► _workspace/02_risk_report.md
         ↓ (đọc 01 + 02b + 02)
[Tầng 4] Báo cáo Điều hành ───────────────► financial_report_executive_summary_vi.md
```

### Giai đoạn 0 — Xác định chế độ thực thi

Kiểm tra `_workspace/` có tồn tại không (Glob: `_workspace/*`) rồi quyết định:

| Trạng thái | Chế độ | Hành động |
|---|---|---|
| `_workspace/` chưa có | **Thực thi lần đầu** | Chạy toàn bộ Giai đoạn 1→5 |
| `_workspace/` có + yêu cầu sửa tầng cụ thể | **Tái thực thi một phần** | Từ tầng đó trở đi (xem bảng dưới) |
| `_workspace/` có + tài liệu mới | **Thực thi mới** | Đổi tên `_workspace/` → `_workspace_prev/`, bắt đầu lại |

**Tái thực thi một phần:**
| Yêu cầu người dùng | Bắt đầu từ |
|---|---|
| "Phân tích lại BCTC" | Tầng 1 → 2 → 3 → 4 |
| "Thuyết minh lại" / "thuyết minh chi tiết hơn" | Tầng 2 → 3 → 4 |
| "Rủi ro lại" | Tầng 3 → 4 |
| "Viết lại báo cáo" / "báo cáo tiếng Việt" | Chỉ Tầng 4 |

### Giai đoạn 1 — Chuẩn bị

1. Phân tích đầu vào: đường dẫn file, tên công ty, năm tài chính, phạm vi phân tích
2. Tạo `_workspace/00_input/`, lưu file đầu vào hoặc ghi đường dẫn
3. Thông báo: "Bắt đầu phân tích BCTC [Tên công ty] [Năm]. Đang xử lý..."

### Giai đoạn 2–5 — Gọi các tầng phân tích

*(chi tiết trong Phần III–VI)*

### Giai đoạn 6 — Tổng kết và báo cáo

1. Xác nhận `financial_report_executive_summary_vi.md` đã tạo
2. Giữ lại `_workspace/` (không xóa — phục vụ truy vết kiểm toán)
3. Báo cáo kết quả người dùng:

```
✅ Phân tích hoàn tất

Các file đã tạo:
- Phân tích BCTC:        _workspace/01_financial_analysis.md
- Phân tích Thuyết minh: _workspace/02b_notes_analysis.md
- Báo cáo Rủi ro:        _workspace/02_risk_report.md
- Báo cáo Điều hành:     financial_report_executive_summary_vi.md

[2–3 dòng phát hiện trọng yếu nhất]
[Số rủi ro HIGH và rủi ro quan trọng nhất]
[Phát hiện trọng yếu từ thuyết minh]
```

### Xử lý lỗi pipeline

| Tình huống | Xử lý |
|---|---|
| Tầng 1 thất bại | 1 lần thử lại; thất bại → yêu cầu người dùng kiểm tra định dạng đầu vào |
| Tầng 2 thất bại | 1 lần thử lại; thất bại → tiếp tục không có 02b, ghi "Thuyết minh chưa phân tích" trong báo cáo |
| Tầng 3 thất bại | Tiếp tục sang Tầng 4 với 01+02b; Section V ghi "Rủi ro chưa phân tích" |
| Tầng 4 thất bại | 1 lần thử lại; thất bại → hướng dẫn người dùng đọc trực tiếp các file workspace |
| Thiếu file đầu vào | Phát hiện ở Giai đoạn 1 → yêu cầu cung cấp tài liệu tài chính |
| OCR cần thiết (PDF scan) | Dùng pdftoppm + Tesseract; lưu kết quả vào `_workspace/00_input/` |

---

## PHẦN III: TẦNG 1 — PHÂN TÍCH BCTC

**Đầu vào:** Tài liệu tài chính từ `_workspace/00_input/`
**Đầu ra:** `_workspace/01_financial_analysis.md`

### Chỉ tiêu cần trích xuất

**Kết quả Hoạt động Kinh doanh (KQHĐKD):**
Doanh thu thuần, Lợi nhuận gộp / Biên gộp, Lợi nhuận từ hoạt động / Biên hoạt động, LNST / Biên ròng, EBITDA (= LNHĐ + Khấu hao), EPS

**Bảng Cân đối Kế toán (BCĐKT):**
Tổng tài sản / Tổng nợ / VCSH, Tỷ số thanh khoản hiện hành (TSNH / Nợ NH), Tỷ số thanh khoản nhanh ((TSNH − HTK) / Nợ NH), Nợ/VCSH, Nợ/Tổng tài sản

**Lưu chuyển Tiền tệ (LCTT):**
LCT từ HĐKD, LCT từ HĐĐT, LCT từ HĐTC, Dòng tiền tự do (FCF = LCT_HĐKD − Chi mua TSCĐ)

**Cấu trúc file đầu ra bắt buộc:**
```
## 1. Tóm tắt KQHĐKD
## 2. Tóm tắt BCĐKT
## 3. Tóm tắt LCTT
## 4. Chỉ số tài chính tổng hợp
## 5. Z-Score (RAW vs ADJUSTED — 3 khoản điều chỉnh)
## 6. Xu hướng theo thời gian (nếu có nhiều năm)
## 7. Ghi chú chất lượng dữ liệu (mục bị thiếu, bất nhất OCR)
## 8. TFP — Năng suất nhân tố tổng hợp (BCTC riêng — per Nguyên tắc 2)
```

---

### A. Z-Score (Altman Modified Z'')

**Công thức:** Z'' = 6,56·X1 + 3,26·X2 + 6,72·X3 + 1,05·X4

**Ngưỡng:** Z'' > 2,6 = An toàn | 1,1 ≤ Z'' ≤ 2,6 = Vùng xám (cảnh báo) | Z'' < 1,1 = Vùng nguy hiểm

#### Ba khoản điều chỉnh trước khi tính X1–X4

**ADJ-1: Quỹ lương dự phòng**
- Nguồn: Thuyết minh → "quỹ dự phòng tiền lương" / "chi phí phải trả lương" / "trích lập dự phòng"
- Nếu tìm thấy: Nợ phải trả −(quỹ lương + điều chỉnh thuế TNDN); VCSH +(sau thuế)
- Không tìm thấy → ghi "Không phát hiện ADJ-1"

**ADJ-2: Tạm ứng cổ tức**
- Nguồn: Thuyết minh → "tạm ứng cổ tức" / "cổ tức phải trả" hạch toán vào Nợ NH tại 31/12
- Nếu tìm thấy: Nợ phải trả −giá trị; Nợ NH −giá trị; VCSH +giá trị
- Không tìm thấy → ghi "Không phát hiện ADJ-2"

**ADJ-3: Nợ mua nguyên liệu qua Tập đoàn**
- Nguồn: Thuyết minh → "phải trả Vinatex" / "mua bông qua tập đoàn" / "nợ nội bộ tập đoàn"
- Nếu tìm thấy: Tái phân loại Phải trả NCC → Vay ngắn hạn *(tổng Nợ NH và tổng Nợ phải trả không thay đổi — X1/X3/X4 không đổi)*
- Không tìm thấy → ghi "Không phát hiện ADJ-3"

#### Công thức biến số
```
X1 = (TSNH − Nợ NH_adj) / TTS cuối kỳ
X2 = (Quỹ ĐTPT + Quỹ khác VCSH + LNSTCPP_adj) / TTS cuối kỳ
X3 = (LNTT + CP lãi vay)_adj / TTS bình quân
X4 = VCSH_adj / Nợ phải trả_adj
```

#### Định dạng đầu ra Z-Score
```
| | RAW | ADJUSTED |
|---|---|---|
| X1 = (TSNH − Nợ NH) / TTS | x,xx | x,xx |
| X2 = LNSTCPP & Quỹ / TTS | x,xx | x,xx |
| X3 = EBIT / TTS bình quân | x,xx | x,xx |
| X4 = VCSH / Nợ phải trả | x,xx | x,xx |
| **Z-Score** | **x,xx** | **x,xx** |

Điều chỉnh đã áp dụng:
- ADJ-1: [mô tả + số tiền] hoặc "Không phát hiện"
- ADJ-2: [mô tả + số tiền] hoặc "Không phát hiện"
- ADJ-3: [mô tả + số tiền] hoặc "Không phát hiện"
[Nếu |Z_raw − Z_adj| > 0,3: ⚠️ Điều chỉnh trọng yếu — chênh lệch x,xx]
```

---

### B. TFP — Năng suất Nhân tố Tổng hợp

> **CHỈ tính từ BCTC riêng — per Nguyên tắc 2. Nếu chỉ có BCTC hợp nhất: dừng lại, ghi "TFP không thể tính".**

#### Bước 1 — Xác định tham số ngành

| Phân khúc | α (vốn) | β (lao động) | Ngưỡng TFP tốt |
|---|---|---|---|
| Sợi-Dệt (thâm dụng vốn) | 0,50 | 0,50 | ≥ 5% |
| May (thâm dụng lao động) | 0,35 | 0,65 | ≥ 10% |
| Kết hợp Sợi-Dệt-May | 0,35 | 0,65 | — |
| Không xác định / mặc định | 0,35 | 0,65 | — |

> Nếu thuyết minh có tỷ trọng doanh thu theo phân khúc → điều chỉnh α/β theo tỷ trọng thực tế. Nêu rõ α/β đã dùng trong output.

#### Bước 2 — Thu thập dữ liệu đầu vào (BCTC riêng)
```
Q  = Doanh thu thuần (năm t và t−1)
K  = TSCĐ thuần cuối kỳ (proxy vốn)
L  = Chi phí nhân công (phương pháp chính — phản ánh chi phí kinh tế thực)
L' = Số nhân viên từ thuyết minh (dùng kiểm chứng chéo)
```

#### Bước 3 — Tốc độ tăng trưởng
```
gQ  = (Q_t  − Q_{t-1})  / Q_{t-1}
gK  = (K_t  − K_{t-1})  / K_{t-1}
gL  = (L_t  − L_{t-1})  / L_{t-1}        ← chi phí nhân công
gL' = (L'_t − L'_{t-1}) / L'_{t-1}       ← đầu người (kiểm chứng)
```

#### Bước 4 — Solow Residual (phương pháp chính)
```
TFP_growth = gQ − α × gK − β × gL

Phân rã đóng góp:
  Vốn:         α × gK
  Lao động:    β × gL
  TFP (phần dư Solow): gQ − α × gK − β × gL
```

#### Bước 5 — Chỉ số TFP tuyệt đối (Level Index)
```
TFP_t    = Q_t / (K_t^α × L_t^β)
Chỉ số   = TFP_t / TFP_{t-1}
```

#### Bước 6 — Kiểm chứng chéo với L' (đầu người)
```
TFP_growth(L') = gQ − α × gK − β × gL'
```
Nếu TFP(chi phí) và TFP(đầu người) trái chiều → giải thích nguyên nhân. Ưu tiên phương pháp chi phí vì đo lường chi phí kinh tế thực tế, không bị méo bởi cắt giảm nhân sự.

#### Bước 7 — Diễn giải TFP

**TFP > 0:** Tăng trưởng doanh thu hiệu quả hơn tốc độ tăng đầu vào — cải tiến quy trình, công nghệ, vận hành. Ngưỡng tốt: Sợi-Dệt ≥ 5%; May ≥ 10%.

**TFP = 0:** Tăng trưởng đúng bằng mức tăng đầu vào — không có lợi thế hiệu quả; tăng trưởng không bền vững nếu thiếu nguồn lực.

**TFP < 0:** Doanh thu tăng chậm hơn (hoặc giảm) so với vốn và lao động — công nghệ lạc hậu, công suất dư thừa, quản trị vận hành yếu. DN đang "mua tăng trưởng" bằng nguồn lực nhưng không tạo ra giá trị tương xứng.

**Bối cảnh ngành Vinatex:**
- *Sợi-Dệt:* TFP âm thường do máy cũ khấu hao chậm, tồn kho sợi tăng khi thị trường yếu
- *May:* TFP âm thường do tỷ lệ nghỉ việc cao, đơn hàng giảm nhưng giữ lao động, chuyển đổi mã hàng chậm

#### Bước 8 — Kiểm tra Cross-Indicators (bắt buộc)

| Tổ hợp tín hiệu | Diễn giải | Hành động |
|---|---|---|
| TFP > 0 nhưng ROE < 0 | Doanh thu tăng hiệu quả nhưng lợi nhuận không giữ lại | Kiểm tra cơ cấu chi phí, định giá, lãi vay |
| TFP < 0 nhưng Z-Score cải thiện | Tái cơ cấu vốn che giấu kém hiệu quả vận hành | ⚠️ Cải thiện Z chưa phản ánh phục hồi thực sự |
| **TFP < 0 VÀ CCC xấu đi** (DIO↑ hoặc DSO↑) | Vừa mất hiệu quả vừa kẹt vốn lưu động | 🔴 **HIGH RISK FLAG — cảnh báo kép** |
| TFP > 0 VÀ Z-Score cải thiện | Phục hồi toàn diện, hai tín hiệu hỗ trợ nhau | Ghi nhận tích cực, tiếp tục theo dõi |

> Nếu phát hiện mâu thuẫn: giải thích ngắn gọn nguyên nhân khả dĩ và độ tin cậy của từng chỉ số.

#### Bước 9 — Định dạng đầu ra TFP

```markdown
## [N]. TFP — Năng suất nhân tố tổng hợp (BCTC Riêng)

> Nguồn: BCTC riêng (per Nguyên tắc 2) | Phương pháp: Solow Residual, Cobb-Douglas
> Tham số: α = [x,xx] (vốn), β = [x,xx] (lao động) | Phân khúc: [Sợi-Dệt / May / Kết hợp]

### Dữ liệu đầu vào
| Chỉ tiêu | Năm t | Năm t−1 | Tăng trưởng |
|---|---|---|---|
| Q — Doanh thu thuần (tỷ VND) | | | gQ = |
| K — TSCĐ thuần cuối kỳ (tỷ VND) | | | gK = |
| L — Chi phí nhân công (tỷ VND) | | | gL = |
| L' — Số nhân viên (người) | | | gL' = |

### Phân rã TFP (Growth Accounting)
| Thành phần | Đóng góp |
|---|---|
| Vốn (α × gK) | |
| Lao động (β × gL) | |
| **TFP — phần dư Solow** | |
| Tổng biến động doanh thu | |

### Chỉ số TFP tuyệt đối
| Năm | TFP = Q / (K^α × L^β) | Chỉ số |
|---|---|---|
| t−1 | | 1,000 (cơ sở) |
| t | | **→ TFP [tăng/giảm] x,x%** |

### Kiểm chứng chéo (L' = đầu người)
TFP(L') = x,x% → [Nhất quán / Trái chiều với TFP(chi phí)] — [giải thích]

### Diễn giải (tiếng Việt)
[Một đoạn văn: (1) TFP bao nhiêu %; (2) ý nghĩa với DN trong bối cảnh ngành; (3) nguyên nhân chính; (4) so sánh với ngưỡng chuẩn ngành nếu có]

### Cross-indicator Check
| Chỉ số | Giá trị | Nhận định |
|---|---|---|
| TFP | | |
| ROE | | |
| Z-Score | | |
| CCC (DIO+DSO−DPO) | | |
| **Phát hiện mâu thuẫn** | | |
[Nếu TFP < 0 VÀ CCC xấu đi: 🔴 HIGH RISK FLAG — cảnh báo kép]
```

---

## PHẦN IV: TẦNG 2 — PHÂN TÍCH THUYẾT MINH BCTC

**Đầu vào:** File OCR gốc (riêng + hợp nhất) + `_workspace/01_financial_analysis.md` (đối chiếu)
**Đầu ra:** `_workspace/02b_notes_analysis.md`

### Nguyên tắc làm việc

1. Đọc toàn bộ thuyết minh của cả báo cáo riêng và hợp nhất. Lỗi OCR → suy luận từ ngữ cảnh, đánh dấu "(ước tính)".
2. Ưu tiên định lượng — trích tất cả số liệu ra dạng bảng. Chỉ có mô tả → đánh dấu "Thông tin định tính".
3. Phân loại mức độ: HIGH / MEDIUM / LOW theo quy mô và rủi ro. Trình bày HIGH trước.
4. So sánh với năm trước nếu số liệu được trình bày song song trong thuyết minh.
5. Đối chiếu với `01_financial_analysis.md` — nêu rõ nếu có bất nhất số liệu.

### 10 Nội dung phân tích bắt buộc

**1. Hàng tồn kho**
- Cơ cấu theo loại (NVL / bán TP / TP / hàng hóa / khác) + tỷ lệ % từng loại
- Biến động so với kỳ trước + nguyên nhân
- Dự phòng giảm giá HTK: số dư đầu/cuối kỳ, trích lập/hoàn nhập trong năm
- Vòng quay HTK = GVHB / HTK bình quân; Số ngày tồn kho (DIO = 365 / vòng quay)

**2. Phải thu / Phải trả**
- Phân tích tuổi nợ phải thu (aging): chưa đến hạn / 1–90 ngày / 91–180 ngày / >180 ngày + dự phòng
- Dự phòng phải thu khó đòi: số dư, biến động, tỷ lệ che phủ
- Phải trả người bán: cơ cấu theo đối tác (lưu ý bên liên quan), kỳ đáo hạn
- DSO = Phải thu bình quân / Doanh thu × 365; DPO = Phải trả bình quân / GVHB × 365

**3. Vốn lưu động & Hiệu quả tài sản**
- Vốn lưu động = TSNH − Nợ NH (bao gồm dấu và so sánh đầu kỳ)
- Chu kỳ tiền mặt (CCC) = DIO + DSO − DPO
- Vòng quay TSCĐ thuần (DT / TSCĐ thuần bình quân), vòng quay tổng tài sản
- Tỷ lệ Khấu hao lũy kế / Nguyên giá TSCĐ (đánh giá mức độ cũ của tài sản)

**4. Cơ cấu Vay nợ & Lãi suất**
- Phân chia ngắn hạn / dài hạn; theo tổ chức cho vay; theo đồng tiền (VND / USD / khác)
- Lãi suất từng khoản (thang lãi suất, cố định / thả nổi)
- Tài sản thế chấp / bảo lãnh gắn với từng khoản vay
- Tổng chi phí lãi vay; lãi suất bình quân gia quyền
- Vi phạm điều khoản vay (covenant breach) nếu có

**5. Rủi ro Tỷ giá**
- Dư nợ ngoại tệ phân theo loại tiền (USD / EUR / JPY...)
- Tỷ giá áp dụng cuối kỳ
- Lãi/lỗ tỷ giá thuần trong năm (phân tách thực hiện + chưa thực hiện)
- Công cụ phòng ngừa rủi ro tỷ giá (hedge) — nếu không có thì ghi nhận rủi ro để mở

**6. Phân tích Chi phí theo Yếu tố**
- Cơ cấu: NVL / nhân công / khấu hao / dịch vụ mua ngoài / chi phí khác
- Thay đổi tỷ lệ từng mục so với kỳ trước
- NVL/Doanh thu; Giá trị gia tăng VA (= DT − NVL) / Doanh thu

**7. Nợ tiềm tàng & Cam kết ngoại bảng**
- Tranh chấp pháp lý đang xử lý + ước tính thiệt hại nếu thua kiện
- Bảo lãnh cho bên thứ ba (đối tượng, số tiền, thời hạn)
- Cam kết thuê hoạt động (tổng + phân kỳ: <1 năm / 1–5 năm / >5 năm)
- Hạn mức tín dụng chưa sử dụng

**8. Giao dịch Bên liên quan**
- Danh sách bên liên quan + quan hệ (mẹ / con / liên kết / ban điều hành...)
- Giao dịch theo loại: bán hàng / mua hàng / vay / cho vay / nhận dịch vụ / khác
- Số dư phải thu / phải trả cuối kỳ với từng bên
- Đánh giá điều kiện giao dịch so với giá thị trường

**9. Chính sách Kế toán Quan trọng**
- Phương pháp ghi nhận doanh thu (thời điểm / thời kỳ)
- Phương pháp tính giá HTK (FIFO / bình quân gia quyền)
- Phương pháp và thời gian khấu hao TSCĐ
- Tiêu chí lập dự phòng các loại
- Thay đổi chính sách kế toán so với kỳ trước + tác động định lượng

**10. Vấn đề Trọng yếu Khác**
- Giả định hoạt động liên tục: đánh giá của Ban Giám đốc + cam kết hỗ trợ từ cổ đông/tập đoàn
- Đoạn nhấn mạnh của kiểm toán viên (Emphasis of Matter / KAM)
- Lỗ lũy kế và tác động đến VCSH (so với vốn điều lệ)
- Thuế hoãn lại chưa ghi nhận: lý do + quy mô
- Sự kiện sau ngày kết thúc kỳ kế toán

**Cấu trúc file đầu ra bắt buộc:**
```
## Phạm vi phân tích và nguồn dữ liệu
## 1. Hàng tồn kho
## 2. Phải thu / Phải trả
## 3. Vốn lưu động & Hiệu quả tài sản
## 4. Cơ cấu Vay nợ & Lãi suất
## 5. Rủi ro Tỷ giá
## 6. Chi phí theo Yếu tố
## 7. Nợ tiềm tàng & Cam kết ngoại bảng
## 8. Giao dịch Bên liên quan
## 9. Chính sách Kế toán Quan trọng
## 10. Vấn đề Trọng yếu Khác
## 11. So sánh Riêng vs Hợp nhất (theo thuyết minh)
## 12. Tổng hợp Phát hiện Trọng yếu (TOP 5)
```

---

## PHẦN V: TẦNG 3 — NHẬN DIỆN RỦI RO

**Đầu vào:** `_workspace/01_financial_analysis.md` + `_workspace/02b_notes_analysis.md` (nếu có)
**Đầu ra:** `_workspace/02_risk_report.md`

### Ngưỡng phân loại rủi ro

**Rủi ro Thanh khoản:**
- Tỷ số thanh khoản hiện hành < 1,0 → HIGH | 1,0–1,5 → MEDIUM
- Tỷ số thanh khoản nhanh < 0,7 → HIGH
- Dòng tiền HĐKD âm liên tiếp → HIGH; FCF âm kéo dài → MEDIUM

**Rủi ro Tín dụng:**
- Nợ/VCSH > 200% → HIGH | 100–200% → MEDIUM
- Hệ số chi trả lãi vay (EBIT / lãi vay) < 1,5 → HIGH
- Nợ ngắn hạn tăng đột biến, tập trung đáo hạn trong 12 tháng

**Rủi ro Vận hành:**
- Biên lợi nhuận gộp giảm liên tiếp ≥ 2 năm
- Lợi nhuận từ hoạt động chuyển sang lỗ
- Chi phí bán hàng + QLDN / Doanh thu tăng nhanh
- Vòng quay HTK giảm mạnh (DIO tăng)

**Rủi ro Thị trường:**
- Doanh thu tăng trưởng âm
- Tập trung doanh thu > 30% vào một khách hàng / sản phẩm
- Rủi ro tỷ giá / nguyên liệu không được phòng ngừa

**Rủi ro Pháp lý:**
- Tỷ lệ an toàn vốn gần ngưỡng quy định
- Chi phí tuân thủ tăng đột biến
- Tranh chấp pháp lý + nợ tiềm tàng (từ thuyết minh 02b)
- Vi phạm điều khoản vay covenant

**Thông tin bổ sung từ 02b (khi file tồn tại):**
- Cam kết ngoại bảng → Rủi ro pháp lý
- Nợ ngoại tệ không phòng ngừa → Rủi ro thị trường
- Vi phạm covenant → Rủi ro tín dụng
- Tập trung giao dịch bên liên quan → Rủi ro vận hành

**Cấu trúc file đầu ra bắt buộc:**
```
## Bảng tóm tắt (HIGH/MEDIUM/LOW — số lượng và rủi ro hàng đầu)
## 1. Rủi ro Thanh khoản
## 2. Rủi ro Tín dụng
## 3. Rủi ro Vận hành
## 4. Rủi ro Thị trường
## 5. Rủi ro Pháp lý
## 6. Kịch bản rủi ro kép (nhiều rủi ro xảy ra đồng thời)
## 7. Khuyến nghị giảm thiểu
```

---

## PHẦN VI: TẦNG 4 — BÁO CÁO ĐIỀU HÀNH TIẾNG VIỆT

**Đầu vào:** `01_financial_analysis.md` + `02b_notes_analysis.md` + `02_risk_report.md`
**Đầu ra chính:** `financial_report_executive_summary_vi.md` (thư mục gốc dự án)
**Đầu ra trung gian:** `_workspace/03_executive_summary_vi.md`

### Nguyên tắc viết báo cáo

1. **Tiếng Việt toàn bộ** — thuật ngữ quốc tế (EBITDA, KPI, ROE...) kèm giải thích tiếng Việt ngắn
2. **Góc nhìn điều hành** — truyền đạt hàm ý kinh doanh; không liệt kê số liệu thuần túy
3. **Hành động trước** — mỗi phần kết thúc bằng hướng hành động cụ thể cho lãnh đạo
4. **Ưu tiên rõ ràng** — vấn đề cấp bách nhất đặt ở đầu
5. **Độ dài** — 5–8 trang (~2.000–3.000 từ); dài hơn làm loãng thông điệp

### Cấu trúc báo cáo (8 phần)

```
# BÁO CÁO PHÂN TÍCH TÀI CHÍNH
# [Tên công ty] | Năm [YYYY] | Kiểm toán: [Tên KTV] ([Ý kiến kiểm toán])

## I. TÓM TẮT ĐIỀU HÀNH
4–5 câu kết luận trọng yếu nhất; không dùng gạch đầu dòng — viết đoạn văn mạch lạc.

## II. KẾT QUẢ KINH DOANH [NĂM]
### 2.1 Doanh thu và lợi nhuận
Bảng so sánh Riêng vs Hợp nhất, năm nay vs năm trước; nhận định xu hướng.
### 2.2 Cấu trúc tài chính
Tổng tài sản / Tổng nợ / VCSH; đòn bẩy; xu hướng lỗ lũy kế.
### 2.3 Dòng tiền
Ba loại hoạt động; chất lượng dòng tiền HĐKD; FCF.

## III. CÁC CHỈ SỐ TÀI CHÍNH CHÍNH
Bảng tổng hợp kèm đánh giá (✅ / ⚠️ / ❌) cho từng chỉ số quan trọng.

## IV. PHÂN TÍCH THUYẾT MINH BCTC (dựa trên 02b)
### 4.1 Hàng tồn kho và Công nợ
### 4.2 Cơ cấu Vay nợ & Lãi suất
### 4.3 Rủi ro Tỷ giá
### 4.4 Chi phí theo Yếu tố (NVL/DT, VA/DT)
### 4.5 Vòng quay Vốn lưu động & CCC
### 4.6 Giao dịch Bên liên quan
### 4.7 Cam kết ngoại bảng & Nợ tiềm tàng
### 4.8 Chính sách Kế toán Quan trọng
[Nếu 02b không có: ghi "Thuyết minh chưa phân tích — đề xuất chạy lại Tầng 2"]

## V. ĐÁNH GIÁ RỦI RO (dựa trên 02)
### 5.1 Bản đồ rủi ro (bảng HIGH/MEDIUM/LOW + số lượng)
### 5.2 Rủi ro nghiêm trọng cần xử lý ngay (HIGH)
### 5.3 Điểm tích cực đối trọng

## VI. SO SÁNH RIÊNG VÀ HỢP NHẤT
Bảng đối chiếu chỉ số chính; lý giải chênh lệch trọng yếu.

## VII. NHẬN XÉT VÀ KIẾN NGHỊ
### 7.1 Nhận xét tổng quan (2–3 đoạn văn)
### 7.2 Kiến nghị hành động
   - Ngắn hạn (0–6 tháng): hành động khẩn cấp
   - Trung hạn (6–18 tháng): cải thiện cơ cấu
   - Theo dõi thường xuyên: KPI và cảnh báo sớm

## VIII. PHỤ LỤC
- Nguồn dữ liệu và ngày kiểm toán
- Lưu ý phương pháp (hiệu chỉnh OCR, giả định tính toán, hạn chế dữ liệu)
---
*Báo cáo lập tự động từ dữ liệu OCR tài liệu kiểm toán gốc. Ngày: [ngày]*
```

### Bảng thuật ngữ chuẩn (Anh → Việt)

| Anh | Việt |
|---|---|
| Revenue | Doanh thu |
| Net Profit / Net Income | Lợi nhuận ròng / sau thuế |
| EBITDA | EBITDA (Lợi nhuận trước lãi vay, thuế và khấu hao) |
| Operating Cash Flow | Dòng tiền từ hoạt động kinh doanh |
| Free Cash Flow (FCF) | Dòng tiền tự do |
| Debt-to-Equity Ratio | Tỷ lệ nợ trên vốn chủ sở hữu |
| Current Ratio | Tỷ số thanh khoản hiện hành |
| Liquidity Risk | Rủi ro thanh khoản |
| Credit Risk | Rủi ro tín dụng |
| Market Risk | Rủi ro thị trường |
| Regulatory Risk | Rủi ro pháp lý |
| Red Flag | Dấu hiệu cảnh báo |
| Executive Summary | Báo cáo tóm tắt điều hành |
| Going Concern | Giả định hoạt động liên tục |
| Notes to Financial Statements | Thuyết minh báo cáo tài chính |
| Total Factor Productivity (TFP) | Năng suất nhân tố tổng hợp |
| Working Capital | Vốn lưu động |
| Cash Conversion Cycle (CCC) | Chu kỳ tiền mặt |
| Days Inventory Outstanding (DIO) | Số ngày tồn kho |
| Days Sales Outstanding (DSO) | Số ngày thu tiền |
| Days Payable Outstanding (DPO) | Số ngày trả tiền |
| Non-controlling Interest (NCI) | Lợi ích cổ đông không kiểm soát |

---

## PHẦN VII: TRI THỨC ĐỊNH KHOẢN TT 99/2025 & TT 133 (dùng khi soát BCTC)

> Tài liệu đầy đủ: `references/so-tay-dinh-khoan-2026.md` (14 nhóm nghiệp vụ, hai cột TT 99 / TT 133, hồ sơ lưu, các điểm ⚠️ cần đối chiếu văn bản gốc). Đọc file này khi cần truy ngược một chỉ tiêu BCTC về bút toán gốc, hoặc khi người dùng hỏi định khoản.

### 7.1 Xác định chế độ kế toán trước khi phân tích (bổ sung vào Danh sách kiểm tra nguồn)

```
□ Kỳ BCTC từ 01/01/2026 trở đi → DN thông thường áp dụng TT 99/2025 (thay TT 200/2014)
□ Mẫu B01-DN tên "Báo cáo tình hình tài chính" → TT 99 | B01a/B01b-DNN + F01-DNN → TT 133 (sửa đổi bởi TT 46/2025)
□ Năm 2026 so với 2025: số liệu năm trước lập theo TT 200 → kiểm tra thuyết minh "điều chỉnh/phân loại lại số liệu so sánh"
□ Ghi vào tiêu đề báo cáo: "Chế độ kế toán: [TT 99/2025 | TT 133/2016 sửa đổi TT 46/2025 | TT 200 (kỳ trước 2026)]"
```

### 7.2 Dấu hiệu bất thường truy từ số dư tài khoản (đưa vào Tầng 1 mục 7 và Tầng 2 mục 10)

| Dấu hiệu trên BCTC / sổ | Bút toán gốc liên quan | Diễn giải & mức cờ |
|---|---|---|
| TK 911 còn số dư cuối kỳ; TK DT/CP chưa về 0 | Kết chuyển cuối kỳ (mục 13) | Khóa sổ chưa hoàn tất → ⚠️ chất lượng số liệu |
| 1381 / 3381 tồn dư lớn, kéo dài qua nhiều kỳ | Thiếu/thừa quỹ, HTK, CCDC chờ xử lý | Chưa có quyết định xử lý → MEDIUM, kiểm tra biên bản kiểm kê |
| 1388 / 3388 phình to bất thường | Chênh lệch NH chưa rõ, khoản nhận trước chưa đủ ĐK ghi vốn, phạt/bồi thường | Có thể che giấu khoản chưa xác định bản chất → đọc thuyết minh |
| 141 tạm ứng quá hạn lớn | Tạm ứng – hoàn ứng (mục 3) | Rủi ro chi phí chưa hợp thức hóa/thất thoát → MEDIUM |
| 242 tăng mạnh so với DT | CCDC, chi phí nhiều kỳ, sửa chữa (2413 → 242) | Nguy cơ "giãn" chi phí làm đẹp LN → kiểm tra bảng phân bổ |
| 2413/2414 (TT 99) hoặc 241 dư lâu | Sửa chữa lớn / nâng cấp / XDCB dở dang | Chậm quyết toán, vốn hóa chưa đúng; lãi vay vốn hóa (VAS 16) làm giảm 635 |
| 3388 (TT 133) hoặc 332 (TT 99) lớn tại 31/12 | Cổ tức đã công bố chưa trả | Liên quan **ADJ-2** Z-Score — DN TT 99 tìm ở TK 332 |
| 3411 tăng nhưng LCTT vay không tương ứng | N 331 / C 3411 (NH giải ngân thẳng NCC) | Giao dịch phi tiền tệ — không có dòng tiền; loại khỏi LCTT, thuyết minh riêng |
| 136/336 giữa đơn vị trực thuộc | DT nội bộ (N 136 / C 511) | Phải loại trừ khi tổng hợp; nếu còn → DT bị thổi phồng |
| 521 lớn (TT 99) / 511 giảm trực tiếp (TT 133) | Chiết khấu TM, giảm giá, hàng bán bị trả lại | Theo dõi tỷ lệ giảm trừ/DT gộp; tăng đột biến → rủi ro chất lượng DT |
| 635 vượt mức, 515 lãi tỷ giá lớn | Lãi/lỗ tỷ giá thu/trả nợ ngoại tệ | Bổ trợ mục 5 Tầng 2 (Rủi ro tỷ giá) |
| 82112 phát sinh (TT 99) | Thuế TNDN bổ sung tối thiểu toàn cầu | Chỉ với tập đoàn đa quốc gia; tách khi tính thuế suất hiệu dụng |
| 2293 / 2294 hoàn nhập lớn | N 2293 / C 642 · N 2294 / C 632 | Hoàn nhập làm tăng LN không từ hoạt động → loại khi đánh giá biên lõi |

### 7.3 Ánh xạ TK ↔ biến phân tích (dùng thống nhất cho Z-Score, TFP, CCC)

| Biến | TT 99/2025 | TT 133 |
|---|---|---|
| Quỹ ĐTPT (X2) | 414 | 418 (không có 414) |
| LNSTCPP (X2) | 421 (4211, 4212) | 421 |
| Cổ tức phải trả (ADJ-2) | 332 | 3388 |
| Chi phí lãi vay (X3) | 635 (chi tiết lãi vay) + lãi vốn hóa 241/627 nếu cần EBIT kinh tế | 635 + 241/154 |
| Chi phí nhân công (TFP – L) | 622 + phần lương trong 627/641/642 (TK 334 PS Có) | 154 + 6421/6422 (TK 334 PS Có) |
| Giá vốn (DIO, DPO) | 632 (đã gồm CP vượt mức, dự phòng HTK) | 632 |
| Thuế TNDN (EBIT, thuế hiệu dụng) | 8211 (82111+82112) + 8212 | 821 |

### 7.4 Quy tắc dùng sổ tay
- Khi trích dẫn định khoản trong báo cáo: ghi rõ **TT 99 hay TT 133** và mục sổ tay.
- Các điểm ⚠️ trong Phần 15 của file tham chiếu → không kết luận khẳng định; ghi "cần đối chiếu văn bản gốc" và gợi ý `leg-search-vbpl`.
- Không dùng sổ tay để thay thế ý kiến kiểm toán; chỉ dùng để truy vết và đặt câu hỏi.

---

## XỬ LÝ LỖI CHUNG

| Tình huống | Xử lý |
|---|---|
| Số liệu mâu thuẫn giữa hai nguồn | Trình bày cả hai + ghi rõ nguồn; không tự chọn một |
| Chỉ tiêu không tính được | Ghi "Không tính được: [lý do]" |
| OCR không rõ số | Suy luận từ ngữ cảnh + đánh dấu "(ước tính)" + ghi chuỗi OCR gốc |
| Mục thuyết minh không có | Ghi "Thuyết minh không đề cập — mức độ trọng yếu thấp hoặc không phát sinh" |
| Thiếu file 02b | Tiếp tục không có; Section IV báo cáo ghi "Thuyết minh chưa phân tích" |
| Loại file không hỗ trợ | Yêu cầu chuyển đổi sang văn bản hoặc dán nội dung trực tiếp |
| Không rõ BCTC riêng hay hợp nhất | Hỏi người dùng xác nhận trước khi chạy bất kỳ tính toán nào |

## Liên kết Skill khác

| Tình huống | Gợi ý skill | Prompt mẫu |
|---|---|---|
| Kết quả cần leo lên tầm chiến lược (NPV, DCF, Crisis) | fin-advisor | "Dùng kết quả phân tích này lập Crisis Playbook 90 ngày" |
| Phát hiện quyết định vượt ngưỡng thẩm quyền | leg-phancap-uq | "Kiểm tra thẩm quyền quyết định đầu tư 80 tỷ" |
| Cần rà soát tuân thủ văn bản đính kèm BCTC | leg-tuanthu | "Rà soát Tờ trình này trước khi trình HĐQT" |
| Phát hiện Z-Score < 2, CFO âm → cần đưa vào DMRR | rmg-qtrr | "Đưa rủi ro tài chính nghiêm trọng vào danh mục QTRR" |
| Cần lập/soát BCTC, bút toán điều chỉnh, khóa sổ theo TT 99 | fin-lap-bctc-tt99 | "Lập BCTC năm 2026 theo TT 99 từ bảng cân đối phát sinh" |
| Cần xác minh hiệu lực TT 99/TT 133/TT 46 | leg-search-vbpl | "Kiểm tra hướng dẫn TK 128 tại TT 99/2025" |

## Câu hỏi mẫu test trigger

✓ "Phân tích BCTC Sợi Phú Bài năm 2025"
✓ "Tính Z-Score có điều chỉnh cho đơn vị X"
✓ "Phân tích thuyết minh BCTC — hàng tồn kho và vay nợ"
✓ "TFP của Dệt May Huế năm nay so với năm trước"
✓ "Đọc BCTC này và cho tôi báo cáo điều hành tiếng Việt"
✓ "Phân tích rủi ro tài chính từ BCTC kiểm toán"
✓ "Số dư TK 1388/3388 lớn bất thường nghĩa là gì?"
✓ "Cổ tức phải trả theo TT 99 hạch toán TK nào?"
✗ "Ai có thẩm quyền ký hợp đồng 150 tỷ?" → leg-phancap-uq
✗ "Chuẩn bị Briefing Book cho HĐQT" → fin-advisor
✗ "Gap Analysis rủi ro đơn vị X" → rmg-qtrr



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
