# Danh mục VBPL lĩnh vực KẾ TOÁN — LuatVietnam (bài ngày 06/10/2026)

**Nguồn (Tier D):** bài "Luật Kế toán mới nhất và văn bản hướng dẫn" —
https://luatvietnam.vn/linh-vuc-khac/luat-ke-toan-moi-nhat-va-van-ban-huong-dan-883-113327-article.html
(bản lưu `_nguon/ke_toan_luatvietnam_113327.html`, tải 28/10/2026).

**Luật gốc:** Luật Kế toán 2015, số 88/2015/QH13 (hiệu lực 01/01/2017) — **Trọng yếu**; được sửa đổi bởi
Luật Quản lý thuế 2025 (108/2025/QH15), Luật 56/2024/QH15 (sửa 9 luật), Luật Quản lý thuế 2019 (38/2019/QH14).
Trạng thái: BH 20/11/2015 · HL 01/01/2017 · Còn hiệu lực (TVPL 28/10/2026).

**Tổng: 29 văn bản hướng dẫn** (bảng dưới, nguyên văn nguồn; ngày hiệu lực là theo nguồn, chưa đối chiếu TVPL).

**Cách dùng:**
- Đây là DANH MỤC tham chiếu, chưa phải căn cứ pháp lý. Trước khi trích Điều/khoản cho case cụ thể
  phải chạy `leg-search-vbpl` (Tier A) xác minh 4 điểm: ngày hiệu lực, trạng thái, văn bản thay thế,
  bản hợp nhất. Cột "Trạng thái (TVPL)" chỉ có giá trị khi đã ghi ngày tra; "chưa xác minh" = chưa tra.
- Cột "Mức liên quan Vinatex" do Agent đánh giá theo đặc thù DN dệt-sợi-nhuộm-may (DN sản xuất XK,
  gia công, nhập NPL, đầu tư nhà xưởng) — không phải của nguồn.
- Cập nhật lại: thay file trong `leg-qc-tai-chinh/references/_nguon/`, khai trạng thái mới vào dict
  `XAC_MINH` trong `build_vbpl_ref.py`, chạy `python -I build_vbpl_ref.py`.

## ⚠️ Lưu ý cho Vinatex
- **Chế độ kế toán DN áp dụng từ 01/01/2026 là TT 99/2025/TT-BTC** (thay TT 200/2014/TT-BTC theo nguồn).
  Đã đọc TT 99 Điều 31 trên TVPL 28/10/2026: TT 99 thay TT 200/2014 từ 01/01/2026, nhưng khoản 2 giữ lại
  một số điểm/khoản của TT 200 (các Điều 38, 40, 45, 47, 54, 57, 62, 63, 67, 71, 74, 77, 92, 93, 94…) cho tới khi
  có VB thay thế — vì vậy TVPL vẫn ghi TT 200 "Còn hiệu lực" (một phần). Hệ thống file BCTC Vinatex đã dùng
  mẫu TT99 (`bctc-tt99-quarterly`).
- Nguồn không liệt kê TT 200/2014; TT 133/2016 (DNNVV) vẫn có trong danh sách.
- Ngoài danh mục: TT 118/2026/TT-BTC về áp dụng IFRS tại Việt Nam — TVPL: ban hành 18/08/2026,
  **hiệu lực 01/01/2027** (chưa có hiệu lực tại 28/10/2026); nội dung chưa đọc.

| TT | Văn bản (nguyên văn nguồn) | Số hiệu | Ngày BH | Trạng thái (TVPL) | Mức liên quan Vinatex |
|----|----------------------------|---------|---------|-------------------|-----------------------|
| | **Nghị định** | | | | |
| 1 | [Nghị định 140/2026/NĐ-CP của Chính phủ về Báo cáo tài chính Nhà nước](https://luatvietnam.vn/tai-chinh/nghi-dinh-140-2026-nd-cp-ve-bao-cao-tai-chinh-nha-nuoc-chinh-phu-ban-hanh-ngay-16-04-2026-432665-d1.html) | 140/2026/NĐ-CP | 16/4/2026 (HL theo nguồn: 16/4/2026) | chưa xác minh | Ít liên quan |
| 2 | [Nghị định 102/2021/NĐ-CP của chính phủ sửa đổi, bổ sung một số điều của các Nghị định về xử phạt vi phạm hành chính trong lĩnh vực thuế, hóa đơn; hải quan; kinh doanh bảo hiểm, kinh doanh xổ số; quản lý, sử dụng tài sản công; thực hành tiết kiệm, chống lãng phí; dự trữ quốc gia; kho bạc nhà nước; kế toán, kiểm toán độc lập](https://luatvietnam.vn/thue/nghi-dinh-102-2021-nd-cp-sua-doi-cac-nghi-dinh-xu-phat-vphc-linh-vuc-thue-hoa-don-hai-quan-kinh-doanh-bao-hiem-xo-so-quan-ly-su-dung-tai-san-cong-212703-d1.html) | 102/2021/NĐ-CP | 16/11/2021 (HL theo nguồn: 01/01/2022) | BH 16/11/2021 · HL 01/01/2022 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 3 | [Nghị định 05/2019/NĐ-CP của Chính phủ về kiểm toán nội bộ](https://luatvietnam.vn/ke-toan/nghi-dinh-05-2019-nd-cp-ve-kiem-toan-noi-bo-170335-d1.html) | 05/2019/NĐ-CP | 22/01/2019 (HL theo nguồn: 01/4/2019) | BH 22/01/2019 · HL 01/04/2019 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 4 | [Nghị định 151/2018/NĐ-CP của Chính phủ về việc sửa đổi, bổ sung một số Nghị định quy định về điều kiện đầu tư, kinh doanh thuộc phạm vi quản lý Nhà nước của Bộ Tài chính](https://luatvietnam.vn/dau-tu/nghi-dinh-151-2018-nd-cp-sua-doi-nghi-dinh-ve-dieu-kien-kinh-doanh-bo-tai-chinh-quan-ly-168605-d1.html) | 151/2018/NĐ-CP | 07/11/2018 (HL theo nguồn: 07/11/2018) | chưa xác minh | Tham khảo |
| 5 | [Nghị định 41/2018/NĐ-CP của Chính phủ về việc quy định xử phạt vi phạm hành chính trong lĩnh vực kế toán, kiểm toán độc lập](https://luatvietnam.vn/vi-pham-hanh-chinh/nghi-dinh-41-2018-nd-cp-xu-phat-vi-pham-hanh-chinh-linh-vuc-ke-toan-160760-d1.html) | 41/2018/NĐ-CP | 12/3/2018 (HL theo nguồn: 01/5/2018) | BH 12/03/2018 · HL 01/05/2018 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 6 | [Nghị định 174/2016/NĐ-CP của Chính phủ về việc quy định chi tiết một số điều của Luật Kế toán](https://luatvietnam.vn/ke-toan/nghi-dinh-174-2016-nd-cp-chinh-phu-111573-d1.html) | 174/2016/NĐ-CP | 30/12/2016 (HL theo nguồn: 01/01/2017) | BH 30/12/2016 · HL 01/01/2017 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| | **Thông tư** | | | | |
| 7 | [Thông tư 58/2026/TT-BTC của Bộ Tài chính hướng dẫn Chế độ kế toán cho doanh nghiệp siêu nhỏ](https://luatvietnam.vn/doanh-nghiep/thong-tu-58-2026-tt-btc-huong-dan-che-do-ke-toan-cho-doanh-nghiep-sieu-nho-435647-d1.html) | 58/2026/TT-BTC | 25/5/2026 (HL theo nguồn: 01/7/2026) | chưa xác minh | Ít liên quan |
| 8 | [Thông tư 152/2025/TT-BTC của Bộ Tài chính hướng dẫn kế toán cho các hộ kinh doanh, cá nhân kinh doanh](https://luatvietnam.vn/ke-toan/thong-tu-152-2025-tt-btc-huong-dan-ke-toan-cho-ho-kinh-doanh-ca-nhan-kinh-doanh-423164-d1.html) | 152/2025/TT-BTC | 31/12/2025 (HL theo nguồn: 01/01/2026) | chưa xác minh | Ít liên quan |
| 9 | [Thông tư 108/2025/TT-BTC của Bộ Tài chính hướng dẫn lập báo cáo tài chính hợp nhất của đơn vị kế toán hành chính, sự nghiệp](https://luatvietnam.vn/tai-chinh/thong-tu-108-2025-tt-btc-huong-dan-lap-bao-cao-tai-chinh-hop-nhat-cho-don-vi-hanh-chinh-420320-d1.html) | 108/2025/TT-BTC | 14/11/2025 (HL theo nguồn: 01/01/2026) | chưa xác minh | Ít liên quan |
| 10 | [Thông tư 101/2025/TT-BTC của Bộ Tài chính hướng dẫn nguyên tắc kế toán áp dụng đối với doanh nghiệp môi giới bảo hiểm](https://luatvietnam.vn/doanh-nghiep/thong-tu-101-2025-tt-btc-huong-dan-nguyen-tac-ke-toan-cho-doanh-nghiep-moi-gioi-bao-hiem-417590-d1.html) | 101/2025/TT-BTC | 29/10/2025 (HL theo nguồn: 01/01/2026) | chưa xác minh | Ít liên quan |
| 11 | [Thông tư 99/2025/TT-BTC của Bộ Tài chính hướng dẫn Chế độ kế toán doanh nghiệp](https://luatvietnam.vn/doanh-nghiep/thong-tu-99-2025-tt-btc-huong-dan-che-do-ke-toan-doanh-nghiep-tu-01-01-2026-417085-d1.html) | 99/2025/TT-BTC | 27/10/2025 (HL theo nguồn: 01/01/2026) | BH 27/10/2025 · HL 01/01/2026 · Còn hiệu lực (TVPL 28/10/2026) | **Trọng yếu** |
| 12 | [Thông tư 46/2025/TT-BTC của Bộ Tài chính sửa đổi, bổ sung, bãi bỏ các Thông tư của Bộ trưởng Bộ Tài chính trong lĩnh vực kế toán, kiểm toán để đẩy mạnh phân cấp, phân quyền và sắp xếp tổ chức chính quyền địa phương 02 cấp](https://luatvietnam.vn/hanh-chinh/thong-tu-46-2025-tt-btc-sua-doi-bo-sung-thong-tu-bo-tai-chinh-ve-ke-toan-kiem-toan-403844-d1.html) | 46/2025/TT-BTC | 20/6/2025 (HL theo nguồn: 01/7/2026) | chưa xác minh | Tham khảo |
| 13 | [Thông tư 71/2024/TT-BTC của Bộ Tài chính hướng dẫn Chế độ kế toán Hợp tác xã, liên hiệp hợp tác xã](https://luatvietnam.vn/tai-chinh/thong-tu-71-2024-tt-btc-cua-bo-tai-chinh-huong-dan-che-do-ke-toan-hop-tac-xa-lien-hiep-hop-tac-xa-368386-d1.html) | 71/2024/TT-BTC | 07/10/2024 (HL theo nguồn: 07/10/2024) | chưa xác minh | Ít liên quan |
| 14 | [Thông tư 24/2024/TT-BTC của Bộ Tài chính hướng dẫn Chế độ kế toán hành chính, sự nghiệp](https://luatvietnam.vn/ke-toan/thong-tu-24-2024-tt-btc-2024-huong-dan-che-do-ke-toan-hanh-chinh-su-nghiep-318570-d1.html) | 24/2024/TT-BTC | 17/4/2024 (HL theo nguồn: 01/01/2025) | chưa xác minh | Ít liên quan |
| 15 | [Thông tư 23/2024/TT-BTC của Bộ Tài chính sửa đổi, bổ sung một số điều của các Thông tư hướng dẫn về quản lý và kiểm tra hoạt động dịch vụ kế toán](https://luatvietnam.vn/ke-toan/thong-tu-23-2024-tt-btc-sua-doi-cac-thong-tu-huong-dan-quan-ly-dich-vu-ke-toan-317982-d1.html) | 23/2024/TT-BTC | 12/4/2024 (HL theo nguồn: 01/7/2024) | chưa xác minh | Ít liên quan |
| 16 | [Thông tư 09/2021/TT-BTC của Bộ Tài chính về việc hướng dẫn kiểm tra hoạt động dịch vụ kế toán](https://luatvietnam.vn/ke-toan/thong-tu-09-2021-tt-btc-huong-dan-kiem-tra-hoat-dong-dich-vu-ke-toan-198620-d1.html) | 09/2021/TT-BTC | 25/01/2021 (HL theo nguồn: 01/4/2021) | chưa xác minh | Ít liên quan |
| 17 | [Thông tư 39/2020/TT-BTC của Bộ Tài chính về việc sửa đổi, bổ sung chế độ báo cáo tại một số Thông tư trong lĩnh vực kế toán, kiểm toán độc lập](https://luatvietnam.vn/ke-toan/thong-tu-39-2020-tt-btc-sua-doi-che-do-bao-cao-tai-mot-so-thong-tu-linh-vuc-ke-toan-183776-d1.html) | 39/2020/TT-BTC | 15/5/2020 (HL theo nguồn: 01/7/2020) | chưa xác minh | Tham khảo |
| 18 | [Thông tư 19/2020/TT-BTC của Bộ Tài chính về việc sửa đổi, bổ sung một số điều của Thông tư 77/2017/TT-BTC ngày 28/7/2017 của Bộ Tài chính hướng dẫn Chế độ kế toán Ngân sách Nhà nước và hoạt động nghiệp vụ Kho bạc Nhà nước](https://luatvietnam.vn/ke-toan/thong-tu-19-2020-tt-btc-sua-doi-thong-tu-77-2017-tt-btc-che-do-ke-toan-ngan-sach-182884-d1.html) | 19/2020/TT-BTC | 31/3/2020 (HL theo nguồn: 15/5/2020) | chưa xác minh | Ít liên quan |
| 19 | [Thông tư 31/2019/TT-NHNN của Ngân hàng Nhà nước Việt Nam về việc quy định hệ thống tài khoản kế toán áp dụng cho tổ chức tài chính vi mô](https://luatvietnam.vn/ke-toan/thong-tu-31-2019-tt-nhnn-he-thong-tai-khoan-ke-toan-ap-dung-cho-to-chuc-tai-chinh-vi-mo-179623-d1.html) | 31/2019/TT-NHNN | 30/12/2019 (HL theo nguồn: 01/3/2020) | chưa xác minh | Ít liên quan |
| 20 | [Thông tư 89/2019/TT-BTC của Bộ Tài chính về việc hướng dẫn kế toán áp dụng đối với Trung tâm Lưu ký Chứng khoán Việt Nam](https://luatvietnam.vn/ke-toan/thong-tu-89-2019-tt-btc-huong-dan-ke-toan-ap-dung-doi-voi-trung-tam-luu-ky-chung-khoan-179920-d1.html) | 89/2019/TT-BTC | 26/12/2019 (HL theo nguồn: 10/02/2020) | chưa xác minh | Ít liên quan |
| 21 | [Thông tư 05/2019/TT-BTC của Bộ Tài chính về việc hướng dẫn kế toán áp dụng cho tổ chức tài chính vi mô](https://luatvietnam.vn/ke-toan/thong-tu-05-2019-tt-btc-bo-tai-chinh-170747-d1.html) | 05/2019/TT-BTC | 25/01/2019 (HL theo nguồn: 01/4/2019) | chưa xác minh | Ít liên quan |
| 22 | [Thông tư 91/2017/TT-BTC của Bộ Tài chính quy định về việc thi, cấp, quản lý chứng chỉ kiểm toán viên và chứng chỉ kế toán viên](https://luatvietnam.vn/ke-toan/thong-tu-91-2017-tt-btc-bo-tai-chinh-117320-d1.html) | 91/2017/TT-BTC | 31/8/2017 (HL theo nguồn: 15/10/2017) | chưa xác minh | Ít liên quan |
| 23 | [Thông tư 77/2017/TT-BTC của Bộ Tài chính về việc hướng dẫn chế độ kế toán ngân sách Nhà nước và hoạt động nghiệp vụ Kho bạc Nhà nước](https://luatvietnam.vn/tai-chinh/thong-tu-77-2017-tt-btc-bo-tai-chinh-116834-d1.html) | 77/2017/TT-BTC | 28/7/2017 (HL theo nguồn: 12/9/2017) | chưa xác minh | Ít liên quan |
| 24 | [Thông tư 296/2016/TT-BTC của Bộ Tài chính hướng dẫn về cấp, thu hồi và quản lý Giấy chứng nhận đăng ký hành nghề dịch vụ kế toán](https://luatvietnam.vn/ke-toan/thong-tu-296-2016-tt-btc-bo-tai-chinh-111274-d1.html) | 296/2016/TT-BTC | 15/11/2016 (HL theo nguồn: 01/01/2017) | chưa xác minh | Ít liên quan |
| 25 | [Thông tư 297/2016/TT-BTC của Bộ Tài chính về việc cấp, quản lý và sử dụng giấy chứng nhận đủ điều kiện kinh doanh dịch vụ kế toán](https://luatvietnam.vn/ke-toan/thong-tu-297-2016-tt-btc-bo-tai-chinh-111470-d1.html) | 297/2016/TT-BTC | 15/11/2016 (HL theo nguồn: 01/01/2017) | chưa xác minh | Ít liên quan |
| 26 | [Thông tư 292/2016/TT-BTC của Bộ Tài chính về việc hướng dẫn cập nhật kiến thức hàng năm cho kế toán viên hành nghề và người đăng ký hành nghề dịch vụ kế toán](https://luatvietnam.vn/ke-toan/thong-tu-292-2016-tt-btc-bo-tai-chinh-111273-d1.html) | 292/2016/TT-BTC | 15/11/2016 (HL theo nguồn: 01/01/2017) | chưa xác minh | Ít liên quan |
| 27 | [Thông tư 271/2016/TT-BTC của Bộ Tài chính về việc quy định mức thu, chế độ thu, nộp phí thẩm định cấp giấy chứng nhận đăng ký hành nghề, giấy chứng nhận đủ điều kiện kinh doanh dịch vụ kế toán, kiểm toán](https://luatvietnam.vn/thue/thong-tu-271-2016-tt-btc-bo-tai-chinh-111042-d1.html) | 271/2016/TT-BTC | 14/11/2016 (HL theo nguồn: 01/01/2017) | chưa xác minh | Ít liên quan |
| 28 | [Thông tư 133/2016/TT-BTC của Bộ Tài chính về việc hướng dẫn Chế độ kế toán doanh nghiệp nhỏ và vừa](https://luatvietnam.vn/doanh-nghiep/thong-tu-133-2016-tt-btc-bo-tai-chinh-108305-d1.html) | 133/2016/TT-BTC | 26/8/2016 (HL theo nguồn: 01/01/2017) | BH 26/08/2016 · HL 01/01/2017 · Còn hiệu lực (TVPL 28/10/2026) | Tham khảo |
| | **Quyết định** | | | | |
| 29 | [Quyết định 286/QĐ-BTC của Bộ Tài chính về việc công bố thủ tục hành chính thay thế lĩnh vực hoạt động kế toán, kiểm toán thuộc phạm vi chức năng quản lý của Bộ Tài chính](https://luatvietnam.vn/hanh-chinh/quyet-dinh-286-qd-btc-2018-thu-tuc-hanh-chinh-thay-the-linh-vuc-ke-toan-kiem-toan-160781-d1.html) | 286/QĐ-BTC | 07/3/2018 (HL theo nguồn: 07/3/2018) | chưa xác minh | Ít liên quan |
