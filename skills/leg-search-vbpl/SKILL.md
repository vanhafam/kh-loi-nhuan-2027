---
name: leg-search-vbpl
description: "Tra cứu và xác minh hiệu lực văn bản pháp luật từ nguồn chính thống (Tier A-D). Trigger: tìm VBPL, kiểm tra hiệu lực, tra cứu NĐ/TT/QĐ, xác minh số hiệu văn bản."
metadata:
  agents: ["LEG-SEARCH", "LEG-CRITIC", "LEG-ROUTER"]
  law_refs: ["vbpl.vn", "congbao.chinhphu.vn", "ssc.gov.vn", "hnx.vn", "scic.com.vn", "thuvienphapluat.vn"]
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

### Bước 2 — Tra cứu theo thứ tự Tier A→B→C→D
**Tier A (ưu tiên 1):** vbpl.vn → congbao.chinhphu.vn → chinhphu.vn
**Tier B (ưu tiên 2):** website Bộ chuyên ngành tương ứng
**Tier C (ưu tiên 3):** ssc.gov.vn / hnx.vn / scic.com.vn
**Tier D (cuối cùng):** thuvienphapluat.vn / luatvietnam.vn

### Bước 3 — Xác minh 4 điểm bắt buộc
1. Ngày có hiệu lực
2. Trạng thái: Còn hiệu lực / Hết hiệu lực / Sửa đổi bổ sung
3. VB thay thế (nếu hết hiệu lực)
4. Có bản hợp nhất không?

### Bước 4 — Lập bộ VB đầy đủ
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

## Chuẩn trích dẫn
`[Loại VB] số [số hiệu]/[năm]/[tên-CQ] ngày [DD/MM/YYYY] của [Cơ quan ban hành]`

Ví dụ: `Nghị định số 47/2021/NĐ-CP ngày 01/04/2021 của Chính phủ về quản trị công ty đại chúng`
