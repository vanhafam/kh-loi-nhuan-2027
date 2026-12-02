---
name: leg-cbtt
description: "Công bố thông tin (CBTT) cho Vinatex — công ty đại chúng niêm yết HNX. Trigger: CBTT, công bố thông tin, báo cáo thường niên, sự kiện CBTT, giao dịch cổ phiếu nội bộ; kiểm tra DN nào đã công bố BCTC quý/bán niên/năm và tải về folder 06 BC kiem toan (check web Quan hệ cổ đông của DN TRƯỚC, vietstock SAU); theo dõi Quý 1 hàng năm các DN đại chúng CBTT ngày dự kiến họp ĐHĐCĐ thường niên / ngày đăng ký cuối cùng (\"DN nào đã thông báo ĐHĐCĐ\", \"lịch ĐHĐCĐ thường niên năm YYYY\")."
agents:
- LEG-CAPITAL
- LEG-COMPLY
law_refs:
- Luật CK 2019 Điều 120-127
- Nghị định 155/2020/NĐ-CP
- Thông tư 96/2020/TT-BTC
- Quy chế HNX
- Thông tư 99/2025/TT-BTC
---

# leg-cbtt — Công bố Thông tin (CBTT)

## CBTT Định kỳ

Bảng dưới áp dụng cho **Tổ chức niêm yết (TCNY)** và **Công ty đại chúng quy mô lớn (CTĐCQML)** (Chương III, Điều 14 TT96/2020/TT-BTC). **Công ty đại chúng thường (không phải TCNY, không đạt ngưỡng quy mô lớn) KHÔNG bị ràng buộc bởi Điều 14** — không bắt buộc CBTT BCTC quý hay BCTC bán niên soát xét, chỉ bắt buộc BCTC năm kiểm toán + BCTN + báo cáo quản trị (nghĩa vụ chung tại Điều 10). Đây là căn cứ cho việc một số DN quy mô nhỏ (VD trong hệ Vinatex: NJC, DCG, BMG, VDN, MGG) không công bố BCTC quý/soát xét bán niên — không phải vi phạm.

**Riêng** = DN không có công ty con / đơn vị kế toán trực thuộc hạch toán riêng. **Hợp nhất (HN)** = DN là công ty mẹ hoặc có đơn vị kế toán trực thuộc hạch toán riêng (đơn vị hạn dài hơn do cần thời gian hợp nhất số liệu).

| Loại | Riêng | Hợp nhất (có công ty con) | Ký bởi | Căn cứ |
|------|-------|---------------------------|--------|--------|
| BCTC quý (tự lập, KHÔNG soát xét) | 20 ngày sau kỳ | 30 ngày sau kỳ | TGĐ + KTT | Khoản 3 Điều 14 |
| BCTC bán niên (đã soát xét) | 5 ngày sau ngày KTV ký, tối đa **45 ngày** sau H1 | 5 ngày sau ngày KTV ký, tối đa **60 ngày** sau H1 | TGĐ + KTT + KTV | Khoản 2 Điều 14 |
| BCTC năm (đã kiểm toán) | 90 ngày sau năm — không phân biệt Riêng/HN theo văn bản đã xác minh | | TGĐ + KTT + KTV | Khoản 1 Điều 10 |
| Báo cáo thường niên | 110 ngày sau năm (hoặc 20 ngày sau khi công bố BCTC năm KT, lấy mốc gần hơn) | | CTHĐQT + TGĐ | Khoản 2 Điều 10 |
| Báo cáo quản trị (năm / bán niên) | 30 ngày sau kỳ | | TGĐ | Khoản 4 Điều 10 |

**Chỉ có BCTC bán niên và BCTC năm mới trải qua soát xét/kiểm toán bởi KTV độc lập. BCTC quý luôn là báo cáo DN tự lập, KHÔNG soát xét** (Luật cho phép DN tự nguyện thuê soát xét BCTC quý nhưng thực tế không xảy ra ở nhóm DN dệt may Vinatex đang theo dõi — không cần tính đến trường hợp này khi rà CBTT định kỳ).

**Ví dụ áp dụng 2026:** H1/2026 kết thúc 30/06/2026 → DN chỉ có Riêng: hạn BCTC bán niên soát xét = 14/08/2026. DN có Hợp nhất: hạn = ~29-30/08/2026. **Không được áp chung một mốc 45 ngày cho mọi DN** — phải xác định DN có công ty con/đơn vị kế toán trực thuộc hay không trước khi tính hạn.

**Bộ BCTC CBTT từ kỳ 2026 (TT 99/2025 thay TT 200/2014):** B01-DN *Báo cáo tình hình tài chính* (tên mới, thay "Bảng cân đối kế toán") · B02-DN · B03-DN · B09-DN. Kiểm tra trước khi đăng:
- Tên mẫu và tiêu đề báo cáo đúng TT 99; thuyết minh nêu chế độ kế toán áp dụng và tác động chuyển đổi số liệu so sánh từ TT 200.
- Chỉ tiêu **Cổ tức, lợi nhuận phải trả (TK 332)** khớp NQ ĐHĐCĐ/HĐQT đã CBTT về chia cổ tức.
- Chi tiết lập/soát số liệu: skill `fin-lap-bctc-tt99`.

## CBTT Bất thường — trong 24 giờ

Quyết định HĐQT quan trọng · thay đổi HĐQT/BKS/TGĐ · ĐHĐCĐ bất thường (triệu tập + kết quả) · giao dịch lớn (>15% VĐL) · vay nợ lớn (>30% VĐL) · khởi kiện/bị kiện trọng yếu · thay đổi KTV · phá sản/giải thể.

**Trong 3 ngày làm việc:** ký kết HĐ quan trọng (>15% tổng tài sản) · kết quả phát hành CK.

**Kênh:** HNX (kênh chính thức) + website VGT (đồng thời).

## Giao dịch Cổ phiếu Nội bộ

**Người nội bộ:** TV HĐQT · TV BKS · TGĐ · P.TGĐ · KTT + vợ/chồng/con chưa thành niên.

**Quy trình:** Đăng ký văn bản gửi HNX + VGT **trước ≥3 ngày LV** → thực hiện giao dịch → báo cáo kết quả HNX + VGT **trong 3 ngày LV** sau giao dịch.

**Cấm giao dịch:** 30 ngày trước CBTT BCTC năm/quý · khi có thông tin nhạy cảm chưa công bố · khi HĐQT đang xem xét giao dịch trọng yếu.

## Xử phạt vi phạm (NĐ 156/2020)
CBTT chậm: 100-150 tr · CBTT sai/thiếu: 150-200 tr · không CBTT giao dịch nội bộ: 100-150 tr · insider trading: 200-500 tr + hình sự (nếu cấu thành tội phạm).

## Cập nhật VBPL (rà soát 2026-08-13 qua leg-search-vbpl)
Đã xác minh qua thuvienphapluat.vn (lọc Lĩnh vực=Chứng khoán × Loại=Nghị định, 14 văn bản): **NĐ 155/2020/NĐ-CP và NĐ 47/2021/NĐ-CP vẫn là căn cứ CBTT hiện hành, chưa bị thay thế**, chỉ có 2 sửa đổi gần đây là NĐ 245/2025/NĐ-CP (11/09/2025) và NĐ 306/2025/NĐ-CP (hiệu lực 09/01/2026, sửa xử phạt vi phạm hành chính lĩnh vực CK). **Không có văn bản nào lĩnh vực Chứng khoán hiệu lực đúng 01/07/2026.** Luật Chứng khoán sửa đổi (kỳ vọng thay khung 2019) vẫn đang ở giai đoạn dự thảo tại Quốc hội, chưa ban hành — theo dõi tiếp qua `leg-search-vbpl`, chưa cần cập nhật nội dung skill này. **[LỖI THỜI từ 13/11/2026 — Luật sửa đổi đã được thông qua, xem mục rà soát 2026-11-23]**
- **Danh mục VBPL Chứng khoán (28/10/2026):** `references/chung_khoan_vbpl_20261028.md` — 41 VB (19 trọng yếu: Luật CK + Luật 56/2024,
  NĐ 155/2020 + 245/2025, NĐ 156/2020 + 128/2021 + 306/2025, TT 96/2020 + 68/2024 + 18/2025 + 08/2026 về CBTT, TT 116/2020, 118/2020, 19/2025…),
  nguồn HOSE T2/2026 + TVPL. Lưu ý: TT 08/2026/TT-BTC (HL 03/02/2026) sửa TT 96/2020 — rà lại bảng hạn CBTT ở trên theo TT này trước khi dùng.

## Sửa bảng "CBTT Định kỳ" — phân biệt Riêng/Hợp nhất (2026-08-16)
Bảng cũ ghi chung một mốc (BCTC quý = 45 ngày, bán niên soát xét = 45 ngày) — **SAI, đã sửa**. Phát hiện khi rà CBTT cho 21 DN đại chúng ngoài Vinatex quan tâm: DN có hợp nhất (TVT, VGT, TCM, MSH, VGG, NDT, M10, PPH, MNB...) chưa thấy công bố bán niên soát xét đến 14/08/2026 tưởng là chậm, nhưng thực ra hạn của họ là ~29-30/08 (60 ngày), không phải 14/08 (45 ngày, chỉ áp dụng DN Riêng).
Xác minh trực tiếp từ văn bản gốc Thông tư 96/2020/TT-BTC (bản PDF đầy đủ, apolatlegal.com, đối chiếu chéo với bảng tóm tắt chính thức tại hnx.vn/huong-dan/chi-tiet-thu-tuc-22-39.html) — Khoản 2 và Khoản 3 Điều 14: BCTC quý chưa soát xét Riêng=20 ngày/Hợp nhất=30 ngày (không phải 45 ngày như bảng cũ ghi nhầm — 45 ngày là mốc cho BCTC quý ĐÃ SOÁT XÉT, không phải quý thường); bán niên soát xét Riêng=45 ngày/Hợp nhất=60 ngày. Đồng thời xác nhận Điều 14 (Chương III) chỉ áp dụng cho TCNY/CTĐCQML — CTĐC thường không bị bắt buộc CBTT BCTC quý/bán niên soát xét, đúng như cơ sở miễn trừ đã ghi nhận cho 5 mã NJC/DCG/BMG/VDN/MGG (xem `project_cbtt_periodic_disclosure_monitoring.md`). BCTC năm 90 ngày và BCTN 110 ngày chưa tìm thấy phân biệt Riêng/HN trong văn bản đã đọc — giữ nguyên một mốc, cần xác minh thêm nếu phát sinh nghi vấn.

## Quy trình kiểm tra + tải BCTC đã CBTT của 21 DN đại chúng (User chỉ định 2026-10-12)

**Trigger:** "check CBTT BCTC quý N", "DN nào đã công bố BCTC Q…", "lấy BCTC về folder 06 BC kiem toan", "check lại BCTC Q3.2026"…

**Danh sách + URL:** `06 BC kiem toan\DS CT dai chung.xlsx` (cột "Địa chỉ web" = trang Quan hệ cổ đông của từng DN — dùng đúng URL này, không đoán domain). 5 mã NJC/DCG/BMG/VDN/MGG miễn BCTC quý/bán niên soát xét (xem bảng CBTT Định kỳ ở trên) — chỉ theo dõi BCTC năm kiểm toán + BCTN.

**THỨ TỰ BẮT BUỘC (yêu cầu của User):**
1. **Bước 1 — Website riêng của DN (trang Quan hệ cổ đông) TRƯỚC.** Lý do: vietstock có độ trễ vài ngày so với web DN (đã bỏ lỡ PPH/VGG/VGT đợt bán niên 2026 nếu chỉ dựa vietstock). Đọc bằng Claude-in-Chrome: site tĩnh → `javascript_tool` lọc `document.body.innerText` theo dòng chứa "2026" + "báo cáo tài chính/quý"; site SPA (VGG, VGT, TCM, MNB, HDM) → click tab "Báo cáo tài chính"/năm 2026 rồi đọc, hoặc dùng `find`. Site đã biết lỗi/không dùng được: TVT (trang QHCĐ trống), MSH (không có mục BCTC), HSM (widget stale), NDT/HUG (đôi khi không truy cập được) → ghi rõ "không đọc được web" thay vì kết luận "chưa công bố".
2. **Bước 2 — Vietstock đối chiếu / bù cho mã không đọc được web.** Dùng trang toàn thị trường theo kỳ: `https://finance.vietstock.vn/tai-lieu/bao-cao-tai-chinh.htm?termid={1..4 = Quý 1..4}&period={YYYY}` (đọc `table tbody tr`: ngày | sàn | mã | tiêu đề), lọc theo 21 mã. Trang per-mã `/{MÃ}/tai-tai-lieu.htm` chỉ hiện 20 tài liệu gần nhất (DN nhiều NQ HĐQT như TNG sẽ đẩy BCTC ra ngoài) — chỉ dùng để lấy link PDF.
3. Chỉ kết luận "chưa công bố" khi CẢ HAI nguồn đều chưa có; mã nào chỉ kiểm tra được 1 nguồn thì ghi rõ.

**Tải về:** `06 BC kiem toan\{YYYY}\Q{n}.{yy}\` — tên `{MÃ} Hop nhat.pdf` / `{MÃ} Rieng.pdf` (DN chỉ có Riêng: `{MÃ}.pdf`); MSH/TCM/TNG vào `DN ngoai\`; bản soát xét bán niên vào subfolder `Soat xet 6T\` với tên `{MÃ}- Soat xet {Hop nhat|Rieng}.pdf`. Link vietstock dạng `.zip` (thường mã UPCoM) → giải nén, chọn đúng bản BCTC tiếng Việt, KHÔNG lấy công văn giải trình/thư UBCK/bản tiếng Anh. Tải bằng `Invoke-WebRequest` kèm User-Agent trình duyệt, verify header `%PDF-`. Không ghi đè file đã có trong folder khi chưa hỏi User.

**Hạn để đánh giá chậm/đúng hạn:** áp bảng CBTT Định kỳ ở trên — phân loại Riêng-only vs có Hợp nhất trước (BCTC quý: Riêng 20 ngày, HN 30 ngày sau kỳ).

**Phân loại do User chốt (2026-10-21) — BCTC quý:**
- **Chỉ có BCTC Riêng → CBTT trước ngày 20 của tháng tiếp theo sau quý:** HDM, SPB, HNI, HUG, TNG.
- **Có cả Hợp nhất → CBTT trước ngày 30 của tháng tiếp theo sau quý:** các mã bắt buộc còn lại (NDT, M10, HSM, HTG, PPH, VGG, MNB, TVT, VGT, TCM, MSH).
- Hệ quả khi rà: từ ngày 21 mà nhóm Riêng chưa có → báo "chậm CBTT"; nhóm HN chỉ đánh giá sau ngày 30.

**Báo cáo cho User:** bảng mã × (web DN / vietstock / đã tải / ghi chú), tách nhóm miễn trừ, nêu mã nào còn trong hạn.

## Theo dõi CBTT ngày dự kiến họp ĐHĐCĐ thường niên — Quý 1 hàng năm (User bổ sung 2026-10-21)

Ngoài BCTC, trong **Quý 1 hàng năm** các công ty đại chúng CBTT về ngày dự kiến tổ chức **ĐHĐCĐ thường niên** (kèm ngày đăng ký cuối cùng — ĐKCC — chốt danh sách cổ đông dự họp). Việc này áp dụng cho **cả 21 mã** trong `DS CT dai chung.xlsx`, **kể cả 5 mã miễn BCTC quý** (NJC/DCG/BMG/VDN/MGG) — mọi công ty cổ phần/đại chúng đều phải họp ĐHĐCĐ thường niên.

**Mốc pháp lý:**
| Nội dung | Mốc | Căn cứ | Mức xác minh |
|---|---|---|---|
| Thời hạn họp ĐHĐCĐ thường niên | Trong 4 tháng kể từ kết thúc năm tài chính (→ 30/04); HĐQT được gia hạn khi cần, tối đa 6 tháng (→ 30/06), trừ Điều lệ quy định khác | Khoản 2 Điều 139 Luật Doanh nghiệp 2020 | Đã xác minh (UBCKNN ssc.gov.vn trích nguyên văn, 2026-10-21) |
| CBTT về việc lập danh sách cổ đông có quyền dự họp (ngày ĐKCC) | Tối thiểu **20 ngày trước ngày ĐKCC** | Văn bản hướng dẫn Luật CK (thuvienphapluat.vn trích dẫn) — **số điều/khoản cụ thể chưa đối chiếu văn bản gốc**, tra qua `leg-search-vbpl` trước khi trích dẫn chính thức | Đã xác minh nội dung, chưa xác minh số điều |
| Hệ quả thực tế | Họp trước 30/04 → ngày ĐKCC thường rơi vào tháng 3 → **thông báo ĐKCC/ngày họp dự kiến xuất hiện chủ yếu trong Quý 1** (tháng 2–3) | Suy ra từ 2 mốc trên | — |

**Quy trình triển khai (User chốt 2026-10-21) — CHỈ chạy khi User yêu cầu, không lập lịch tự động:**
1. **Chỉ xem web Quan hệ cổ đông của DN** (URL cột "Địa chỉ web" trong `DS CT dai chung.xlsx`) — **KHÔNG đối chiếu vietstock** (khác quy trình BCTC). Tìm mục "Đại hội cổ đông"/"Thông báo ngày đăng ký cuối cùng"/"Nghị quyết HĐQT về việc tổ chức ĐHĐCĐ". Kỹ thuật đọc web giống phần BCTC ở trên (curl tĩnh → firecrawl `links` + `waitFor` cho EzIR/SPA). Web không đọc được → ghi "không đọc được web", không suy đoán.
2. Ghi nhận cho mỗi mã: **ngày công bố thông báo · ngày ĐKCC · ngày họp dự kiến · hình thức (trực tiếp/trực tuyến) · địa điểm · ghi chú (VD có NQ HĐQT gia hạn họp)** — chỉ ghi sự kiện, **không gắn cờ đánh giá** chậm/đúng hạn.
3. **Tổng hợp = 1 sheet MỚI trong file `06 BC kiem toan\DS CT dai chung.xlsx`** (đường dẫn đầy đủ: `D:\ONEDRIVE_HAPV\VINATEX\Du lieu nguon VGT - Documents\02 Tai chinh\02 Tai chinh\06 BC kiem toan\DS CT dai chung.xlsx`), tên sheet gợi ý `DHDCD {YYYY}`, 21 dòng theo thứ tự mã ở Sheet1, kèm cột link văn bản nguồn trên web DN. **Không động vào Sheet1/sheet đã có**; nếu sheet năm đó đã tồn tại → cập nhật dòng, không xoá số liệu User đã sửa tay (hỏi trước khi ghi đè). File đang mở → dừng, báo User.
4. Báo cáo cho User = chính sheet đó + tóm tắt ngắn trong chat (mã nào đã/chưa thông báo). Sau ĐHĐCĐ có thể nối tiếp: CBTT Nghị quyết + Biên bản ĐHĐCĐ (CBTT bất thường 24h — xem mục trên).

## Quy chế CBTT nội bộ Vinatex (cập nhật B8 — 11/11/2026)
- **QĐ 177/QĐ-TĐDMVN 22/10/2025** (HĐQT, lấy ý kiến bằng văn bản; thay QC CBTT kèm QĐ 387/2017; SGDCK: HNX; số QĐ trên ảnh viết tay — lấy theo tên file): Đ2.7 người nội bộ; Đ4 người thực hiện CBTT (thông báo UBCK/SGDCK trong 24h khi chỉ định); Đ8 định kỳ (BCTC năm 10 ngày sau BC kiểm toán, ≤ 90 ngày; bán niên 05 ngày, ≤ 45 ngày; quý 30 ngày; BCTN 20 ngày sau BCTC năm); Đ9 bất thường 24h — h) DN trở thành/không còn là công ty con, liên kết, giải thể công ty con/liên kết; i) giao dịch người nội bộ được thông qua; Đ13 giao dịch người nội bộ (công bố trước ≥ 03 ngày làm việc, kết quả 05 ngày); Đ14 đơn vị gửi thông tin định kỳ trước hạn 1 ngày làm việc, bất thường trong 12h.
- Liên quan NĐD: sự kiện tại DN có vốn làm đổi tư cách con/liên kết kích hoạt CBTT 24h của Tập đoàn → NĐD báo trong 12h (đề xuất đưa vào Quy định NĐD sửa đổi).

## Cập nhật VBPL (rà soát 2026-11-23 — chỉ VB liên quan công việc Vinatex)

- **Luật sửa đổi, bổ sung một số điều của Luật Chứng khoán** — Quốc hội thông qua 13/11/2026, chờ số hiệu/HL. Câu "Luật Chứng khoán sửa đổi vẫn đang ở giai đoạn dự thảo" ở mục rà soát 2026-08-13 đã LỖI THỜI. Cho tới khi luật có HL và có NĐ/TT hướng dẫn mới, căn cứ CBTT vẫn là Luật CK 2019 + NĐ 155/2020 + TT 96/2020 (sửa bởi TT 08/2026). Việc cần làm khi có số hiệu: đọc toàn văn, đối chiếu hạn CBTT, nghĩa vụ công ty đại chúng, giao dịch người nội bộ; cập nhật bảng hạn CBTT của skill này.
- TVPL 20/10–23/11/2026: không có Nghị định/Thông tư mới lĩnh vực Chứng khoán.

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
