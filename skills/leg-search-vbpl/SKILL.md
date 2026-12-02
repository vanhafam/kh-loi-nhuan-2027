---
name: leg-search-vbpl
description: "Tra cứu và xác minh hiệu lực văn bản pháp luật từ nguồn chính thống (Tier A-D), bao gồm tra cứu qua Claude in Chrome trên tài khoản trả phí thuvienphapluat.vn (tanpv3004, gói Pháp lý chuyên sâu). Trigger: tìm VBPL, kiểm tra hiệu lực, tra cứu NĐ/TT/QĐ, xác minh số hiệu văn bản, liệt kê văn bản mới hiệu lực từ ngày X, rà soát VBPL theo lĩnh vực cho các Agent Leg."
agents:
- LEG-SEARCH
- LEG-CRITIC
- LEG-ROUTER
law_refs:
- vbpl.vn
- congbao.chinhphu.vn
- ssc.gov.vn
- hnx.vn
- scic.com.vn
- thuvienphapluat.vn (tài khoản trả phí)
---

# leg-search-vbpl — Tra cứu & Xác minh VBPL

## Mục đích
Cung cấp nguồn văn bản pháp luật chính xác, cập nhật, có xác minh hiệu lực từ nguồn chính thống Tier A-D.

## Căn cứ pháp lý
Không áp dụng (đây là skill tra cứu nguồn, không tư vấn nội dung).

## Quy trình

### Bước 1 — Phân tích yêu cầu
- Loại VB: Luật / Nghị định / Thông tư / Quyết định / Công văn
- Lĩnh vực: DN, CK, lao động, đầu tư, thuế, hải quan, cạnh tranh, SCIC
- Mục đích: tìm mới / xác minh hiệu lực / tìm VB hướng dẫn / VB thay thế

### Bước 2 — Xác định chính xác văn bản cần lấy TRƯỚC khi fetch toàn văn
Không fetch toàn văn ngay. Trước tiên xác định đúng: loại VB + số hiệu + năm +
cơ quan ban hành — bằng cách search (không phải fetch trực tiếp URL đoán mò):

- Dùng Claude in Chrome mở `vbpl.vn`, tìm theo số hiệu/từ khóa
- Xác nhận: đúng 1 kết quả khớp, hay có nhiều VB trùng số hiệu khác năm/cơ quan
  (rất hay xảy ra ở VN — vd nhiều "Thông tư 01" của các Bộ khác nhau)
- Nếu mơ hồ → hỏi lại user, KHÔNG tự chọn văn bản "có vẻ đúng nhất"

### Bước 3 — Tra cứu theo thứ tự Tier A→B→C→D
**Tier A (ưu tiên 1):** vbpl.vn → congbao.chinhphu.vn → chinhphu.vn
**Tier A' (xác minh hiệu lực chéo, ưu tiên khi cần lọc số lượng lớn theo lĩnh vực/loại VB):** **thuvienphapluat.vn qua Claude in Chrome, tài khoản trả phí `tanpv3004` (gói Pháp lý chuyên sâu)** — xem mục "Phương pháp tra cứu qua Claude in Chrome" bên dưới. Tài khoản trả phí cho phép xem "Tình trạng hiệu lực" (Còn/Hết hiệu lực) mà bản miễn phí ẩn đi, và có bộ lọc kết hợp Lĩnh vực × Loại văn bản × Ngày hiệu lực mà firecrawl/web search không tái tạo được.
**Tier B (ưu tiên 2):** website Bộ chuyên ngành tương ứng
**Tier C (ưu tiên 3):** ssc.gov.vn / hnx.vn / scic.com.vn
**Tier D (cuối cùng, khi không có Chrome/không đăng nhập được):** thuvienphapluat.vn qua firecrawl (không xác minh được trạng thái hiệu lực đầy đủ) / luatvietnam.vn

### Bước 4 — Trích xuất toàn văn theo protocol tool + tự validate + tự retry
Nguồn Tier A (vbpl.vn, congbao.chinhphu.vn) thường chặn fetch đơn giản hoặc JS-render. **PDF gốc chinhphu.vn/datafiles.chinhphu.vn qua firecrawl cũng hay bị lỗi encode font tiếng Việt** (chữ cái đúng nhưng dấu thanh sai be bét, vd "CỘNG HOÀ" đọc thành "CÕNG HOÀ" — đã gặp thực tế khi trích NĐ 181/2026 và NĐ 365/2025) — PDF gốc chỉ dùng để xác minh số hiệu/ngày/người ký, không dùng để trích dẫn nội dung điều khoản khi chưa qua bước validate dưới đây.

**4.1 — Thử tool theo thứ tự, dừng ngay khi có kết quả ĐẠT (xem 4.2):**
1. Claude in Chrome trên URL nguồn Tier A (vbpl.vn / congbao.chinhphu.vn)
2. Nếu (1) không đạt → Firecrawl scrape cùng URL (format: markdown)
3. Nếu (2) không đạt → chuyển sang nguồn Tier tiếp theo, lặp lại (1)-(2)
4. Nếu hết Tier A-C mà vẫn không đạt → dùng Tier D, ghi rõ trong output
   "nguồn tham khảo Tier D — nên đối chiếu lại với Tier A khi có thể"
5. `web_fetch` thường — chỉ dùng fallback cuối cùng, nhiều khả năng bị chặn/thiếu nội dung với trang chính phủ VN

**4.2 — Tiêu chí ĐẠT (agent tự kiểm tra, không cần user nhắc):**
- [ ] Trang có xác nhận trạng thái hiệu lực rõ ràng (không phải trang lỗi/404/chặn bot)
- [ ] Độ dài văn bản hợp lý với loại VB (một Nghị định/Luật đầy đủ thường >1500 từ —
      nếu ra <500 từ, nhiều khả năng bị cắt cụt → tự động retry bằng tool khác, KHÔNG báo kết quả này)
- [ ] Có đủ số Điều — nếu văn bản gốc có "Điều 1... Điều N" mà bản lấy được nhảy cóc
      số Điều (vd thiếu Điều 5-8) → tự động retry
- [ ] Không có dấu hiệu ký tự vỡ/encoding lỗi (áp cùng logic garbled-ratio như skill `vinatex-doc2md` — so % ký tự dấu tiếng Việt bị vỡ giữa các bản trích, ưu tiên bản garbled-ratio thấp nhất)

**4.3 — Nếu cả 2 tool đều fail ở mọi Tier:** báo rõ cho user "không lấy được toàn văn
đáng tin cậy, đây là tóm tắt từ [nguồn] — cần anh xác minh thủ công", KHÔNG tự bịa
nội dung Điều khoản từ kiến thức có sẵn (vi phạm Nguyên tắc toàn vẹn dữ liệu cuối skill này).

### Bước 5 — Xác minh 4 điểm bắt buộc
1. Ngày có hiệu lực
2. Trạng thái: Còn hiệu lực / Hết hiệu lực / Sửa đổi bổ sung
3. VB thay thế (nếu hết hiệu lực)
4. Có bản hợp nhất không?

### Bước 6 — Xác minh chéo với Điều khoản trọng yếu
Nếu văn bản ảnh hưởng quyết định lớn (thẩm quyền, tỷ lệ %, mốc thời gian) — lấy
lại đúng Điều đó từ 1 nguồn Tier khác, đối chiếu. Nếu lệch → báo cả 2 bản, không
tự chọn bản "có vẻ đúng hơn".

### Bước 7 — Lập bộ VB đầy đủ
- VB gốc + Tất cả sửa đổi/bổ sung + NĐ/TT hướng dẫn + CV hướng dẫn quan trọng

## Danh mục VB kế toán cần theo dõi hiệu lực (cập nhật 11/2026)

| VB | Trạng thái cần biết | Ghi chú |
|---|---|---|
| Thông tư 99/2025/TT-BTC — chế độ kế toán DN | Áp dụng từ 01/01/2026 | Thay thế TT 200/2014/TT-BTC |
| Thông tư 200/2014/TT-BTC | ❌ Hết hiệu lực khi TT 99 có hiệu lực | Căn cứ cũ trong quy chế/hợp đồng → cảnh báo đỏ, đề xuất thay bằng TT 99 |
| Thông tư 133/2016/TT-BTC — kế toán DNNVV | Còn hiệu lực, **sửa đổi bởi TT 46/2025/TT-BTC** | Trích dẫn phải kèm VB sửa đổi |
| VAS 16 — Chi phí đi vay | Còn áp dụng | Căn cứ vốn hóa lãi vay |

> Khi các skill tài chính (`fin-lap-bctc-tt99`, `fin-rep-analyst`) gắn cờ ⚠️ "cần đối chiếu văn bản gốc" cho một định khoản → tra Điều/Phụ lục tương ứng của TT 99 hoặc TT 133 và trả phiếu tra cứu.

## Output format

**Phiếu tra cứu VBPL:**

| Tên VB | Số hiệu | Ngày BH | Cơ quan | Trạng thái | Nguồn | Điều khoản liên quan |
|--------|---------|---------|---------|-----------|-------|----------------------|
| ... | ... | ... | ... | ✅ Còn HLực / ❌ Hết HLực | [link] | Điều X, Y |

**Cảnh báo đỏ** (nếu có):
```
⚠️ CẢNH BÁO: [Tên VB] ĐÃ HẾT HIỆU LỰC
   → Văn bản thay thế: [tên + số hiệu VB mới]
   → Hành động: Dừng sử dụng căn cứ cũ, cập nhật ngay
```

## Công cụ trích xuất nội dung — nguyên tắc chọn tool

Xem Bước 4 ở trên cho protocol đầy đủ (thứ tự thử tool + tiêu chí ĐẠT + auto-retry). Nguyên tắc chọn nhanh theo tình huống:

1. **Claude in Chrome** — ưu tiên khi cần tra 1 văn bản cụ thể, cần tương tác
   (bấm vào "Xem văn bản hợp nhất", chuyển tab lịch sử sửa đổi...)
2. **Firecrawl** — ưu tiên khi cần crawl/lấy nhiều văn bản cùng lúc theo batch,
   không cần tương tác, cần markdown sạch để agent xử lý tiếp
3. **web_fetch thường** — chỉ dùng fallback cuối, nhiều khả năng bị chặn/thiếu
   nội dung với các trang chính phủ VN

## Phương pháp tra cứu qua Claude in Chrome (thuvienphapluat.vn)

**Khi nào dùng:** cần liệt kê nhiều văn bản theo lĩnh vực/loại/ngày hiệu lực cùng lúc (vd "tất cả Nghị định lĩnh vực Đầu tư hiệu lực từ 1/7/2026") — việc mà firecrawl/web search không làm được vì đây là dữ liệu sau đăng nhập, lọc động qua form ASP.NET WebForms.

**Bước 0 — Kiểm tra đăng nhập:** `navigate` tới `https://thuvienphapluat.vn/`, chụp screenshot xác nhận góc phải trên hiện "Tài khoản: tanpv3004" (không tự nhập mật khẩu — nếu chưa đăng nhập, dừng và báo User tự đăng nhập trong Chrome).

**Bước 1 — Vào trang tra cứu nhanh:** click link "Thời điểm Áp dụng" trong khối "Tra cứu nhanh" ở trang chủ, hoặc navigate thẳng tới:
`https://thuvienphapluat.vn/page/searchfast.aspx?effect=-6&fields={F}&type={T}&bdate=13/08/1946&edate=13/08/2026&lan=1&sort=3&chlbg={NGÀY_BẮT_ĐẦU}&chlend={NGÀY_KẾT_THÚC}&fasttype=0`

Điều hướng trực tiếp bằng URL (navigate) hoạt động tin cậy — không bắt buộc phải click UI — miễn đủ các tham số trên. Dùng `get_page_text` (không phải screenshot) để đọc kết quả nhanh, gọn.

**Tham số quan trọng:**
- `fields` = mã Lĩnh vực, Ngành. Bảng mã hay dùng cho Vinatex: Doanh nghiệp=1, Đầu tư=2, Thương mại=3, Xuất nhập khẩu=4, Chứng khoán=7, Kế toán-Kiểm toán=9, Lao động-Tiền lương=10, Thủ tục Tố tụng=18, Tài chính nhà nước=19, Thuế-Phí-Lệ Phí=6. `fields=0` = Tất cả.
- `type` = mã Loại văn bản: Luật=10, Nghị định=11, Nghị quyết=13, Thông tư=23, Quyết định=17. `type=0` = Tất cả (dễ bị lẫn Quyết định hành chính cấp tỉnh, nên tránh khi cần văn bản trung ương).
- `sort=3` = sắp xếp theo Ngày có hiệu lực, giảm dần — đây là mẹo quan trọng nhất: **không cần dò đúng ngày hiệu lực trong `chlbg/chlend`**, chỉ cần đặt `chlbg` gần ngày mục tiêu (vd cùng ngày hoặc vài tuần trước) và `chlend` = hôm nay, rồi đọc cột "Hiệu lực:" của từng kết quả — vì đã sort giảm dần, các văn bản đúng ngày mục tiêu sẽ nằm ở đầu danh sách liên tục, dừng đọc khi ngày hiệu lực bắt đầu lệch khỏi ngày cần tìm.
- Phân trang: thêm `&page=N` vào cuối URL (lấy đúng theo link "Trang sau" mà trang tự sinh, không tự đoán cấu trúc).

**Quirk đã gặp — PHẢI xử lý:**
- Filter `effect=-6` (radio "Còn hiệu lực từ") **không lọc theo đúng ngày hiệu lực** như tên gợi ý — nó trả về toàn bộ văn bản "còn hiệu lực" bất kể ngày (vd query "Tất cả × Tất cả × 1/7/2026-1/7/2026" trả về 205,470 kết quả lẫn cả văn bản hiệu lực khác ngày). **Không dùng filter này để lọc chính xác theo ngày** — luôn dùng kỹ thuật sort=3 + đọc cột Hiệu lực mô tả ở trên.
- Kết hợp `fields={X}&type=11` (Nghị định) đôi khi trả "Không tìm thấy văn bản nào!" nếu `chlbg` đặt quá xa trong quá khứ (vd `13/08/1946`) — đặt `chlbg` gần hiện tại hơn (vd trong vòng 1 năm) để tránh lỗi này. Đã test ổn định với `chlbg` = khoảng 1-2 tháng trước ngày mục tiêu.
- Nếu cần đổi giá trị dropdown qua UI (click) thay vì URL: dropdown native `<select>` không hiện overlay trong screenshot — dùng `computer` click vào ref của combobox rồi `key: Escape` (đóng dropdown, giữ focus) rồi gõ ký tự đầu tên lựa chọn (typeahead, có thể cần gõ 2 lần nếu trùng chữ cái đầu với option khác đứng trước) thay vì cố click vào option trong screenshot.
- `find`/`read_page` với `filter: interactive` là cách nhanh nhất để lấy `ref` của 2 combobox (Lĩnh vực, Loại văn bản) và nút "Tìm kiếm" — trang có nhiều phần tử trùng tên (2 nút "Tìm kiếm" khác nhau), luôn ưu tiên ref đầu tiên (nằm trong form filter, không phải ô tìm kiếm phụ ở cuối trang).

## Danh mục VBPL theo lĩnh vực đã nạp (dùng làm điểm xuất phát rà soát)
- **HR / lao động / BHXH / ATVSLĐ / Thuế TNCN** — 119 VB, LuatVietnam cập nhật tới 24/10/2026:
  `leg-lao-dong/references/hr_vbpl_luatvietnam_20261024.md`. LuatVietnam cập nhật danh sách này định kỳ
  (Google Sheet tải trực tiếp bằng link `.../export?format=xlsx`, không cần Chrome) → so bản mới với bản cũ
  để phát hiện văn bản mới; vẫn phải xác minh hiệu lực theo Bước 3-5 trước khi dùng.
- **Thuế** (301 VB, tới 12/10/2026), **Kế toán** (29 VB, 06/10/2026), **Tài chính DN** (danh sách Agent đề xuất,
  chờ xác minh): `leg-qc-tai-chinh/references/` — sinh bằng `build_vbpl_ref.py` cùng thư mục.
- **Xây dựng** (25 VB hướng dẫn Luật XD 2025, hiệu lực 01/7/2026): `leg-qc-dau-tu/references/xay_dung_vbpl_luatvietnam_20260629.md`.
- **Đợt 2 (28/10/2026, sinh bằng `leg-qc-tai-chinh/references/build_vbpl_ref_2.py`, mỗi dòng ghi nguồn S…):**
  Chứng khoán 41 VB → `leg-cbtt/references/chung_khoan_vbpl_20261028.md`; Đầu tư 10 VB → `leg-qc-dau-tu/references/dau_tu_vbpl_20261028.md`;
  Thương mại 28 VB → `leg-hop-dong/references/thuong_mai_vbpl_20261028.md`; XNK–Hải quan 28 VB và Thương mại quốc tế
  9 VB (Agent đề xuất) → `leg-hop-dong-xnk/references/`. Trạng thái TVPL khai chung dict `XAC_MINH` của `build_vbpl_ref.py`.
- **Cloudflare:** tra liên tục ~70 lượt (hoặc sau CAPTCHA) TVPL bật trang "Just a moment…" cho cả fetch lẫn tải trang —
  dừng, nhờ User tự mở/tải lại 1 trang TVPL (tự bấm xác minh nếu có), thử lại 1 VB trước rồi mới tra tiếp, cách 6–8 giây.
  Bài tổng hợp trên TVPL (không phải trang tìm kiếm) vẫn lấy được bằng `firecrawl_scrape` khi curl bị chặn.
- **Tra trạng thái hàng loạt trên TVPL:** trong tab đã đăng nhập, `fetch('/page/tim-van-ban.aspx?keyword=<số hiệu>&match=True&area=0')`
  rồi đọc khối kết quả (`div.content-0/1`, tiêu đề `.nqTitle`, dòng "Ban hành / Hiệu lực / Tình trạng"). Khớp số hiệu
  NGUYÊN VĂN (vd `48/2024/QH15` khác `48/2024/UBTVQH15`). Tra quá nhanh (~25 lượt liên tiếp) → TVPL hiện "mã bảo vệ
  tìm kiếm" và trả trang rỗng: dừng, nhờ User tự nhập mã, sau đó tra chậm (cách vài giây/lượt).

## Chuẩn trích dẫn
`[Loại VB] số [số hiệu]/[năm]/[tên-CQ] ngày [DD/MM/YYYY] của [Cơ quan ban hành]`

Ví dụ: `Nghị định số 47/2021/NĐ-CP ngày 01/04/2021 của Chính phủ về quản trị công ty đại chúng`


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
