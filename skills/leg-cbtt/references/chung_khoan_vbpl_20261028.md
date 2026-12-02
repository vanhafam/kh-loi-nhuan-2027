# Danh mục VBPL lĩnh vực CHỨNG KHOÁN (công ty đại chúng, CBTT, chào bán)

**Nguồn danh mục:**
- S1 — HOSE, "Hệ thống văn bản pháp lý chứng khoán tại Việt Nam" (T2/2026) — https://staticfile.hsx.vn/Uploads/UploadDocuments/2453338/TH_He%20thong%20VBPL%20ve%20TTCK_T2.2026.pdf (lưu `_nguon/chung_khoan_hose_T2_2026.pdf`)
- S2 — TVPL, "Luật Chứng khoán mới nhất năm 2026 và tổng hợp văn bản hướng dẫn" — https://thuvienphapluat.vn/chinh-sach-phap-luat-moi/vn/ho-tro-phap-luat/tu-van-phap-luat/105894/luat-chung-khoan-moi-nhat-va-tong-hop-van-ban-huong-dan (lưu `_nguon/chung_khoan_tvpl_105894.html`)
- S3 — LuatVietnam trang lĩnh vực Chứng khoán (28/10/2026) nêu TT 138/2026/TT-BTC hướng dẫn NĐ 200/2026/NĐ-CP

**Tổng: 41 văn bản, 19 trọng yếu.** Lập 28/10/2026.

**Cách dùng:**
- Đây là DANH MỤC tham chiếu, chưa phải căn cứ pháp lý. Trước khi trích Điều/khoản cho case cụ thể
  phải chạy `leg-search-vbpl` (Tier A) xác minh 4 điểm: ngày hiệu lực, trạng thái, văn bản thay thế,
  bản hợp nhất. Cột "Trạng thái (TVPL)" chỉ có giá trị khi đã ghi ngày tra; "chưa xác minh" = chưa tra.
- Cột "Mức liên quan Vinatex" do Agent đánh giá theo đặc thù DN dệt-sợi-nhuộm-may (DN sản xuất XK,
  gia công, nhập NPL, đầu tư nhà xưởng) — không phải của nguồn.
- Cập nhật lại: thay file trong `leg-qc-tai-chinh/references/_nguon/`, khai trạng thái mới vào dict
  `XAC_MINH` trong `build_vbpl_ref.py`, chạy `python -I build_vbpl_ref.py`.
- Cột "Nguồn": mã S… = nguồn liệt kê VB đó; "Agent" = Agent đề xuất, không nguồn nào liệt kê.

## ⚠️ Lưu ý cho Vinatex
- Liên quan Vinatex: VGT và nhiều DN thành viên là **công ty đại chúng / niêm yết** → trọng yếu là CBTT
  (TT 96/2020 + 3 TT sửa đổi), quản trị công ty đại chúng (NĐ 155/2020 + NĐ 245/2025, TT 116/2020), chào bán/
  phát hành, sở hữu nước ngoài, xử phạt. Hạn CBTT chi tiết đã có trong `leg-cbtt`.
- S1 (T2/2026) và S2 vẫn liệt kê NĐ 153/2020 — TVPL 28/10/2026: hết HL 05/06/2026, thay bằng NĐ 200/2026.
- Quy chế của Sở GDCK/VSDC (S1 liệt kê 8 quy chế VNX) không đưa vào danh mục QPPL này; tra khi cần.

## Luật

| Số hiệu | Nội dung (theo nguồn, rút gọn) | Nguồn | Trạng thái (TVPL) | Mức liên quan Vinatex |
|---------|------|------|------|------|
| 54/2019/QH14 | Luật Chứng khoán 2019 (HL 01/01/2021) | S1,S2 | BH 26/11/2019 · HL 01/01/2021 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 56/2024/QH15 | Luật sửa đổi Luật Chứng khoán, Luật Kế toán, Luật Kiểm toán độc lập… (HL 01/01/2025) | S1,S2 | BH 29/11/2024 · HL 01/01/2025 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |

## Nghị định

| Số hiệu | Nội dung (theo nguồn, rút gọn) | Nguồn | Trạng thái (TVPL) | Mức liên quan Vinatex |
|---------|------|------|------|------|
| 155/2020/NĐ-CP | Quy định chi tiết thi hành một số điều của Luật Chứng khoán (công ty đại chúng, chào bán, quản trị công ty) | S1,S2 | BH 31/12/2020 · HL 01/01/2021 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 245/2025/NĐ-CP | Sửa đổi NĐ 155/2020/NĐ-CP (HL 11/9/2025) | S1,S2 | BH 11/09/2025 · HL 11/09/2025 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 156/2020/NĐ-CP | Xử phạt VPHC trong lĩnh vực chứng khoán và TTCK | S1,S2 | BH 31/12/2020 · HL 01/01/2021 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 128/2021/NĐ-CP | Sửa đổi NĐ 156/2020/NĐ-CP | S1,S2 | BH 30/12/2021 · HL 01/01/2022 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 306/2025/NĐ-CP | Sửa đổi NĐ 156/2020 và NĐ 158/2020 (HL 09/01/2026) | S1,S2 | BH 25/11/2025 · HL 09/01/2026 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 200/2026/NĐ-CP | Chào bán, giao dịch trái phiếu DN riêng lẻ (thay NĐ 153/2020) | S3 | BH 05/06/2026 · HL 05/06/2026 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 153/2020/NĐ-CP | Trái phiếu DN riêng lẻ — S1/S2 còn liệt kê nhưng đã hết HL | S1,S2 | BH 31/12/2020 · HL 01/01/2021 · ⛔ Hết hiệu lực: 05/06/2026 (TVPL 28/10/2026) — VB cùng chủ đề mới: NĐ 200/2026/NĐ-CP (BH/HL 05/06/2026, đúng ngày NĐ 153 hết HL) + TT 138/2026/TT-BTC hướng dẫn (HL 01/10/2026) | Ít liên quan |
| 65/2022/NĐ-CP | Sửa đổi NĐ 153/2020/NĐ-CP | S2 | chưa xác minh | Ít liên quan |
| 08/2023/NĐ-CP | Sửa đổi, ngưng hiệu lực một số điều các NĐ về trái phiếu DN riêng lẻ | S2 | chưa xác minh | Ít liên quan |
| 158/2020/NĐ-CP | Chứng khoán phái sinh và TTCK phái sinh | S1,S2 | chưa xác minh | Ít liên quan |

## Thông tư — công bố thông tin, công ty đại chúng, quản trị công ty

| Số hiệu | Nội dung (theo nguồn, rút gọn) | Nguồn | Trạng thái (TVPL) | Mức liên quan Vinatex |
|---------|------|------|------|------|
| 96/2020/TT-BTC | Hướng dẫn công bố thông tin trên TTCK | S1,S2 | BH 16/11/2020 · HL 01/01/2021 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 68/2024/TT-BTC | Sửa đổi các TT về giao dịch, bù trừ, công ty chứng khoán và CBTT | S1,S2 | BH 18/09/2024 · HL 02/11/2024 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 18/2025/TT-BTC | Sửa đổi TT 119/2020 và TT 96/2020 (CBTT) | S1,S2 | BH 26/04/2025 · HL 05/05/2025 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 08/2026/TT-BTC | Sửa đổi TT 96/2020 (CBTT), TT 120/2020, TT 121/2020 (HL 03/02/2026) | S1,S2 | BH 03/02/2026 · HL 03/02/2026 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 116/2020/TT-BTC | Hướng dẫn quản trị công ty áp dụng đối với công ty đại chúng | S1 | BH 31/12/2020 · HL 15/02/2021 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 118/2020/TT-BTC | Chào bán, phát hành chứng khoán, chào mua công khai, mua lại cổ phiếu, đăng ký/hủy công ty đại chúng | S1 | BH 31/12/2020 · HL 15/02/2021 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 115/2025/TT-BTC | Sửa đổi TT 118/2020/TT-BTC | S2 | BH 15/12/2025 · HL 28/01/2026 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 19/2025/TT-BTC | Đăng ký công ty đại chúng, hủy tư cách công ty đại chúng, báo cáo vốn điều lệ đã góp được kiểm toán | S1,S2 | BH 05/05/2025 · HL 05/05/2025 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 120/2020/TT-BTC | Giao dịch cổ phiếu niêm yết, đăng ký giao dịch, chứng chỉ quỹ, trái phiếu DN… | S1,S2 | BH 31/12/2020 · HL 15/02/2021 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 51/2021/TT-BTC | Nghĩa vụ của tổ chức, cá nhân trong hoạt động đầu tư nước ngoài trên TTCK | S1 | BH 30/06/2021 · HL 16/08/2021 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 20/2025/TT-BTC | Sửa đổi TT 51/2021/TT-BTC | S1 | BH 05/05/2025 · HL 20/06/2025 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 76/2024/TT-BTC | CBTT và báo cáo về chào bán, giao dịch trái phiếu DN riêng lẻ | S1 | chưa xác minh | Tham khảo |
| 138/2026/TT-BTC | Hướng dẫn NĐ 200/2026/NĐ-CP (trái phiếu DN riêng lẻ) | S3 | BH 25/09/2026 · HL 01/10/2026 · Còn hiệu lực (TVPL 28/10/2026) | Tham khảo |
| 119/2020/TT-BTC | Đăng ký, lưu ký, bù trừ, thanh toán giao dịch chứng khoán | S1 | chưa xác minh | Tham khảo |
| 14/2025/TT-BTC | Sửa đổi TT 119/2020 và TT 58/2021 | S1,S2 | chưa xác minh | Ít liên quan |
| 117/2020/TT-BTC | Phương pháp tính khoản thu trái pháp luật, số lợi bất hợp pháp | S1 | chưa xác minh | Ít liên quan |
| 73/2023/TT-BTC | Sửa đổi TT 117/2020/TT-BTC | S1,S2 | chưa xác minh | Ít liên quan |

## Thông tư — tổ chức kinh doanh chứng khoán, quỹ, giám sát (ít liên quan DN sản xuất)

| Số hiệu | Nội dung (theo nguồn, rút gọn) | Nguồn | Trạng thái (TVPL) | Mức liên quan Vinatex |
|---------|------|------|------|------|
| 91/2020/TT-BTC | Chỉ tiêu an toàn tài chính của tổ chức kinh doanh chứng khoán | S1 | chưa xác minh | Ít liên quan |
| 102/2025/TT-BTC | Sửa đổi TT 91/2020/TT-BTC | S2 | chưa xác minh | Ít liên quan |
| 95/2020/TT-BTC | Giám sát giao dịch chứng khoán | S1 | chưa xác minh | Ít liên quan |
| 138/2025/TT-BTC | Sửa đổi TT 95/2020 và TT 06/2022 | S2 | chưa xác minh | Ít liên quan |
| 98/2020/TT-BTC | Hoạt động và quản lý quỹ đầu tư chứng khoán | S1 | chưa xác minh | Ít liên quan |
| 136/2025/TT-BTC | Sửa đổi TT 98/2020/TT-BTC | S2 | chưa xác minh | Ít liên quan |
| 99/2020/TT-BTC | Hoạt động của công ty quản lý quỹ | S1 | chưa xác minh | Ít liên quan |
| 121/2020/TT-BTC | Hoạt động của công ty chứng khoán | S1 | chưa xác minh | Ít liên quan |
| 135/2025/TT-BTC | Hành nghề chứng khoán | S2 | chưa xác minh | Ít liên quan |
| 88/2025/TT-BTC | Chế độ báo cáo của công ty quản lý quỹ, chi nhánh, VPĐD | S2 | chưa xác minh | Ít liên quan |
| 58/2021/TT-BTC | Hướng dẫn NĐ 158/2020 (chứng khoán phái sinh) | S1 | chưa xác minh | Ít liên quan |
| 122/2025/TT-BTC | Chứng quyền có bảo đảm | S1 | chưa xác minh | Ít liên quan |
