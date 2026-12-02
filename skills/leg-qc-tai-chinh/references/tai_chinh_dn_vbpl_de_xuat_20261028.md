# Danh mục VBPL TÀI CHÍNH DOANH NGHIỆP (nói chung) — DANH SÁCH ĐỀ XUẤT, CHỜ XÁC MINH

**Nguồn:** KHÔNG có danh mục tổng hợp từ LuatVietnam/TVPL cho "tài chính DN nói chung" — đây là danh sách
**Agent đề xuất** ngày 28/10/2026 theo phạm vi User chốt ("Tài chính cho DN nói chung, không phân biệt có vốn
NN hay không"), ưu tiên VB liên quan trực tiếp DN dệt may. **Không dùng làm căn cứ** cho tới khi cột
Trạng thái có kết quả tra TVPL. Tên VB ở đây là mô tả chủ đề, không phải trích nguyên văn.

**Tổng: 17 văn bản đề xuất — đã tra TVPL đủ (28/10/2026).** Phát hiện khi tra: NĐ 153/2020 (trái phiếu DN
riêng lẻ) hết HL 05/06/2026 → bổ sung NĐ 200/2026 + TT 138/2026; NĐ 91/2015 hết HL 01/01/2026 (VB thay thế chưa tra).

**Cách dùng:**
- Đây là DANH MỤC tham chiếu, chưa phải căn cứ pháp lý. Trước khi trích Điều/khoản cho case cụ thể
  phải chạy `leg-search-vbpl` (Tier A) xác minh 4 điểm: ngày hiệu lực, trạng thái, văn bản thay thế,
  bản hợp nhất. Cột "Trạng thái (TVPL)" chỉ có giá trị khi đã ghi ngày tra; "chưa xác minh" = chưa tra.
- Cột "Mức liên quan Vinatex" do Agent đánh giá theo đặc thù DN dệt-sợi-nhuộm-may (DN sản xuất XK,
  gia công, nhập NPL, đầu tư nhà xưởng) — không phải của nguồn.
- Cập nhật lại: thay file trong `leg-qc-tai-chinh/references/_nguon/`, khai trạng thái mới vào dict
  `XAC_MINH` trong `build_vbpl_ref.py`, chạy `python -I build_vbpl_ref.py`.

- Mảng Chứng khoán (Luật 54/2019/QH14, NĐ 155/2020/NĐ-CP, TT 96/2020/TT-BTC về CBTT…) và Đầu tư sẽ có danh
  mục riêng (đợt cập nhật tiếp theo) — không gộp vào đây.

## Doanh nghiệp, quản trị

| Số hiệu | Chủ đề (Agent ghi, chưa phải tên chính thức) | Trạng thái (TVPL) |
|---------|------|------|
| 59/2020/QH14 | Luật Doanh nghiệp 2020 | BH 17/06/2020 · HL 01/01/2021 · Còn hiệu lực (TVPL 28/10/2026) |
| 76/2025/QH15 | Luật sửa đổi, bổ sung Luật Doanh nghiệp (hiệu lực 01/07/2025 theo tin LuatVietnam) | BH 17/06/2025 · HL 01/07/2025 · Còn hiệu lực (TVPL 28/10/2026) |
| 47/2021/NĐ-CP | Nghị định hướng dẫn Luật Doanh nghiệp | BH 01/04/2021 · HL 01/04/2021 · Còn hiệu lực (TVPL 28/10/2026) |
| 168/2025/NĐ-CP | Nghị định về đăng ký doanh nghiệp | BH 30/06/2025 · HL 01/07/2025 · Còn hiệu lực (TVPL 28/10/2026) |

## Vốn nhà nước tại DN (áp dụng khi có vốn NN — Vinatex/VGT là DN có vốn NN)

| Số hiệu | Chủ đề (Agent ghi, chưa phải tên chính thức) | Trạng thái (TVPL) |
|---------|------|------|
| 68/2025/QH15 | Luật Quản lý và đầu tư vốn nhà nước tại doanh nghiệp | BH 14/06/2025 · HL 01/08/2025 · Còn hiệu lực (TVPL 28/10/2026) |
| 91/2015/NĐ-CP | Nghị định về đầu tư vốn NN vào DN và quản lý, sử dụng vốn, tài sản tại DN — TVPL: hết HL 01/01/2026; VB thay thế chưa tra | BH 13/10/2015 · HL 01/12/2015 · ⛔ Hết hiệu lực: 01/01/2026 (TVPL 28/10/2026) |

## Chế độ tài chính trong DN

| Số hiệu | Chủ đề (Agent ghi, chưa phải tên chính thức) | Trạng thái (TVPL) |
|---------|------|------|
| 45/2013/TT-BTC | Thông tư hướng dẫn chế độ quản lý, sử dụng và trích khấu hao TSCĐ | BH 25/04/2013 · HL 10/06/2013 · Còn hiệu lực (TVPL 28/10/2026) |
| 48/2019/TT-BTC | Thông tư hướng dẫn trích lập và xử lý các khoản dự phòng | BH 08/08/2019 · HL 10/10/2019 · Còn hiệu lực (TVPL 28/10/2026) |
| 16/2023/QH15 | Luật Giá 2023 | BH 19/06/2023 · HL 01/07/2024 · Còn hiệu lực (TVPL 28/10/2026) |
| 255/2026/NĐ-CP | Nghị định quản lý thuế đối với giao dịch liên kết (xem thêm danh mục Thuế) | BH 30/06/2026 · HL 01/07/2026 · Còn hiệu lực (TVPL 28/10/2026) |

## Huy động vốn, ngoại hối, thanh toán

| Số hiệu | Chủ đề (Agent ghi, chưa phải tên chính thức) | Trạng thái (TVPL) |
|---------|------|------|
| 200/2026/NĐ-CP | Nghị định về chào bán, giao dịch trái phiếu DN riêng lẻ tại thị trường trong nước (thay NĐ 153/2020) | BH 05/06/2026 · HL 05/06/2026 · Còn hiệu lực (TVPL 28/10/2026) |
| 138/2026/TT-BTC | Thông tư hướng dẫn NĐ 200/2026/NĐ-CP về trái phiếu DN riêng lẻ | BH 25/09/2026 · HL 01/10/2026 · Còn hiệu lực (TVPL 28/10/2026) |
| 153/2020/NĐ-CP | Nghị định cũ về trái phiếu DN riêng lẻ — KHÔNG dùng, giữ để tra lịch sử | BH 31/12/2020 · HL 01/01/2021 · ⛔ Hết hiệu lực: 05/06/2026 (TVPL 28/10/2026) — VB cùng chủ đề mới: NĐ 200/2026/NĐ-CP (BH/HL 05/06/2026, đúng ngày NĐ 153 hết HL) + TT 138/2026/TT-BTC hướng dẫn (HL 01/10/2026) |
| 219/2013/NĐ-CP | Nghị định về quản lý vay, trả nợ nước ngoài của DN không được Chính phủ bảo lãnh | BH 26/12/2013 · HL 15/02/2014 · Còn hiệu lực (TVPL 28/10/2026) |
| 12/2022/TT-NHNN | Thông tư hướng dẫn quản lý ngoại hối đối với vay, trả nợ nước ngoài của DN | BH 30/09/2022 · Còn hiệu lực (TVPL 28/10/2026) — đã sửa đổi bởi TT 80/2025/TT-NHNN (BH 31/12/2025, còn hiệu lực) |
| 28/2005/PL-UBTVQH11 | Pháp lệnh Ngoại hối (sửa đổi bởi Pháp lệnh 06/2013/UBTVQH13) | BH 13/12/2005 · HL 01/06/2006 · Còn hiệu lực (TVPL 28/10/2026) |
| 52/2024/NĐ-CP | Nghị định về thanh toán không dùng tiền mặt | BH 15/05/2024 · HL 01/07/2024 · Còn hiệu lực (TVPL 28/10/2026) |
