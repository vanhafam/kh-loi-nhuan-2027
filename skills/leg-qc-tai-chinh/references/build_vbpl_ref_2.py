"""Đợt 2 (28/10/2026): danh mục VBPL Đầu tư, Chứng khoán, Thương mại, XNK - Hải quan, Thương mại quốc tế.

Khác đợt 1 (build_vbpl_ref.py): không có 1 bảng nguồn duy nhất cho mỗi mảng → mỗi dòng ghi rõ NGUỒN nào
liệt kê nó (mã S… ở đầu file .md). Mô tả = nội dung nguồn, rút gọn; dòng "Agent đề xuất" = không có trong
nguồn nào, số hiệu theo hiểu biết của Agent → BẮT BUỘC tra TVPL trước khi dùng.
Trạng thái lấy chung dict XAC_MINH của build_vbpl_ref.py (khai kết quả tra TVPL vào đó).

Chạy:  python -I build_vbpl_ref_2.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_vbpl_ref import trang_thai, ghi, CACH_DUNG  # noqa: E402

SKILLS = Path(__file__).resolve().parent.parent.parent
MUC = {"TY": "**Trọng yếu**", "TK": "Tham khảo", "IT": "Ít liên quan"}
BANG = ("| Số hiệu | Nội dung (theo nguồn, rút gọn) | Nguồn | Trạng thái (TVPL) | Mức liên quan Vinatex |\n"
        "|---------|------|------|------|------|")


def bang(nhom_list):
    out, n, n_ty = [], 0, 0
    for nhom, rows in nhom_list:
        out.append(f"\n## {nhom}\n\n{BANG}")
        for so, mo_ta, nguon, muc in rows:
            out.append(f"| {so} | {mo_ta} | {nguon} | {trang_thai(so)} | {MUC[muc]} |")
            n += 1
            n_ty += muc == "TY"
    return "\n".join(out), n, n_ty


def xuat(path, tieu_de, nguon_md, nhom_list, luu_y):
    body, n, n_ty = bang(nhom_list)
    head = (f"# {tieu_de}\n\n**Nguồn danh mục:**\n{nguon_md}\n\n"
            f"**Tổng: {n} văn bản, {n_ty} trọng yếu.** Lập 28/10/2026.\n\n{CACH_DUNG}"
            "- Cột \"Nguồn\": mã S… = nguồn liệt kê VB đó; \"Agent\" = Agent đề xuất, không nguồn nào liệt kê.\n"
            f"\n## ⚠️ Lưu ý cho Vinatex\n{luu_y}\n")
    path.parent.mkdir(parents=True, exist_ok=True)
    ghi(path, head + body + "\n")


# ---------------------------------------------------------------------------------------------
CK_NGUON = """- S1 — HOSE, "Hệ thống văn bản pháp lý chứng khoán tại Việt Nam" (T2/2026) — https://staticfile.hsx.vn/Uploads/UploadDocuments/2453338/TH_He%20thong%20VBPL%20ve%20TTCK_T2.2026.pdf (lưu `_nguon/chung_khoan_hose_T2_2026.pdf`)
- S2 — TVPL, "Luật Chứng khoán mới nhất năm 2026 và tổng hợp văn bản hướng dẫn" — https://thuvienphapluat.vn/chinh-sach-phap-luat-moi/vn/ho-tro-phap-luat/tu-van-phap-luat/105894/luat-chung-khoan-moi-nhat-va-tong-hop-van-ban-huong-dan (lưu `_nguon/chung_khoan_tvpl_105894.html`)
- S3 — LuatVietnam trang lĩnh vực Chứng khoán (28/10/2026) nêu TT 138/2026/TT-BTC hướng dẫn NĐ 200/2026/NĐ-CP"""
CK = [
    ("Luật", [
        ("54/2019/QH14", "Luật Chứng khoán 2019 (HL 01/01/2021)", "S1,S2", "TY"),
        ("56/2024/QH15", "Luật sửa đổi Luật Chứng khoán, Luật Kế toán, Luật Kiểm toán độc lập… (HL 01/01/2025)", "S1,S2", "TY"),
    ]),
    ("Nghị định", [
        ("155/2020/NĐ-CP", "Quy định chi tiết thi hành một số điều của Luật Chứng khoán (công ty đại chúng, chào bán, quản trị công ty)", "S1,S2", "TY"),
        ("245/2025/NĐ-CP", "Sửa đổi NĐ 155/2020/NĐ-CP (HL 11/9/2025)", "S1,S2", "TY"),
        ("156/2020/NĐ-CP", "Xử phạt VPHC trong lĩnh vực chứng khoán và TTCK", "S1,S2", "TY"),
        ("128/2021/NĐ-CP", "Sửa đổi NĐ 156/2020/NĐ-CP", "S1,S2", "TY"),
        ("306/2025/NĐ-CP", "Sửa đổi NĐ 156/2020 và NĐ 158/2020 (HL 09/01/2026)", "S1,S2", "TY"),
        ("200/2026/NĐ-CP", "Chào bán, giao dịch trái phiếu DN riêng lẻ (thay NĐ 153/2020)", "S3", "TY"),
        ("153/2020/NĐ-CP", "Trái phiếu DN riêng lẻ — S1/S2 còn liệt kê nhưng đã hết HL", "S1,S2", "IT"),
        ("65/2022/NĐ-CP", "Sửa đổi NĐ 153/2020/NĐ-CP", "S2", "IT"),
        ("08/2023/NĐ-CP", "Sửa đổi, ngưng hiệu lực một số điều các NĐ về trái phiếu DN riêng lẻ", "S2", "IT"),
        ("158/2020/NĐ-CP", "Chứng khoán phái sinh và TTCK phái sinh", "S1,S2", "IT"),
    ]),
    ("Thông tư — công bố thông tin, công ty đại chúng, quản trị công ty", [
        ("96/2020/TT-BTC", "Hướng dẫn công bố thông tin trên TTCK", "S1,S2", "TY"),
        ("68/2024/TT-BTC", "Sửa đổi các TT về giao dịch, bù trừ, công ty chứng khoán và CBTT", "S1,S2", "TY"),
        ("18/2025/TT-BTC", "Sửa đổi TT 119/2020 và TT 96/2020 (CBTT)", "S1,S2", "TY"),
        ("08/2026/TT-BTC", "Sửa đổi TT 96/2020 (CBTT), TT 120/2020, TT 121/2020 (HL 03/02/2026)", "S1,S2", "TY"),
        ("116/2020/TT-BTC", "Hướng dẫn quản trị công ty áp dụng đối với công ty đại chúng", "S1", "TY"),
        ("118/2020/TT-BTC", "Chào bán, phát hành chứng khoán, chào mua công khai, mua lại cổ phiếu, đăng ký/hủy công ty đại chúng", "S1", "TY"),
        ("115/2025/TT-BTC", "Sửa đổi TT 118/2020/TT-BTC", "S2", "TY"),
        ("19/2025/TT-BTC", "Đăng ký công ty đại chúng, hủy tư cách công ty đại chúng, báo cáo vốn điều lệ đã góp được kiểm toán", "S1,S2", "TY"),
        ("120/2020/TT-BTC", "Giao dịch cổ phiếu niêm yết, đăng ký giao dịch, chứng chỉ quỹ, trái phiếu DN…", "S1,S2", "TY"),
        ("51/2021/TT-BTC", "Nghĩa vụ của tổ chức, cá nhân trong hoạt động đầu tư nước ngoài trên TTCK", "S1", "TY"),
        ("20/2025/TT-BTC", "Sửa đổi TT 51/2021/TT-BTC", "S1", "TY"),
        ("76/2024/TT-BTC", "CBTT và báo cáo về chào bán, giao dịch trái phiếu DN riêng lẻ", "S1", "TK"),
        ("138/2026/TT-BTC", "Hướng dẫn NĐ 200/2026/NĐ-CP (trái phiếu DN riêng lẻ)", "S3", "TK"),
        ("119/2020/TT-BTC", "Đăng ký, lưu ký, bù trừ, thanh toán giao dịch chứng khoán", "S1", "TK"),
        ("14/2025/TT-BTC", "Sửa đổi TT 119/2020 và TT 58/2021", "S1,S2", "IT"),
        ("117/2020/TT-BTC", "Phương pháp tính khoản thu trái pháp luật, số lợi bất hợp pháp", "S1", "IT"),
        ("73/2023/TT-BTC", "Sửa đổi TT 117/2020/TT-BTC", "S1,S2", "IT"),
    ]),
    ("Thông tư — tổ chức kinh doanh chứng khoán, quỹ, giám sát (ít liên quan DN sản xuất)", [
        ("91/2020/TT-BTC", "Chỉ tiêu an toàn tài chính của tổ chức kinh doanh chứng khoán", "S1", "IT"),
        ("102/2025/TT-BTC", "Sửa đổi TT 91/2020/TT-BTC", "S2", "IT"),
        ("95/2020/TT-BTC", "Giám sát giao dịch chứng khoán", "S1", "IT"),
        ("138/2025/TT-BTC", "Sửa đổi TT 95/2020 và TT 06/2022", "S2", "IT"),
        ("98/2020/TT-BTC", "Hoạt động và quản lý quỹ đầu tư chứng khoán", "S1", "IT"),
        ("136/2025/TT-BTC", "Sửa đổi TT 98/2020/TT-BTC", "S2", "IT"),
        ("99/2020/TT-BTC", "Hoạt động của công ty quản lý quỹ", "S1", "IT"),
        ("121/2020/TT-BTC", "Hoạt động của công ty chứng khoán", "S1", "IT"),
        ("135/2025/TT-BTC", "Hành nghề chứng khoán", "S2", "IT"),
        ("88/2025/TT-BTC", "Chế độ báo cáo của công ty quản lý quỹ, chi nhánh, VPĐD", "S2", "IT"),
        ("58/2021/TT-BTC", "Hướng dẫn NĐ 158/2020 (chứng khoán phái sinh)", "S1", "IT"),
        ("122/2025/TT-BTC", "Chứng quyền có bảo đảm", "S1", "IT"),
    ]),
]
CK_LUU_Y = """- Liên quan Vinatex: VGT và nhiều DN thành viên là **công ty đại chúng / niêm yết** → trọng yếu là CBTT
  (TT 96/2020 + 3 TT sửa đổi), quản trị công ty đại chúng (NĐ 155/2020 + NĐ 245/2025, TT 116/2020), chào bán/
  phát hành, sở hữu nước ngoài, xử phạt. Hạn CBTT chi tiết đã có trong `leg-cbtt`.
- S1 (T2/2026) và S2 vẫn liệt kê NĐ 153/2020 — TVPL 28/10/2026: hết HL 05/06/2026, thay bằng NĐ 200/2026.
- Quy chế của Sở GDCK/VSDC (S1 liệt kê 8 quy chế VNX) không đưa vào danh mục QPPL này; tra khi cần."""

# ---------------------------------------------------------------------------------------------
DT_NGUON = """- S1 — LuatVietnam, "Danh mục văn bản quy định chi tiết Luật Đầu tư tiếp tục được áp dụng từ 01/3/2026" (12/03/2026, theo NQ 10/2026/NQ-CP) — https://luatvietnam.vn/tin-van-ban-moi/danh-muc-van-ban-quy-dinh-chi-tiet-luat-dau-tu-tiep-tuc-duoc-ap-dung-tu-01-3-2026-186-107624-article.html (lưu `_nguon/dau_tu_luatvietnam_107624.html`)
- S2 — LuatVietnam, "Điểm mới Nghị định 96/2026/NĐ-CP hướng dẫn thi hành Luật Đầu tư" (04/04/2026) — https://luatvietnam.vn/doanh-nghiep/diem-moi-nghi-dinh-96-2026-nd-cp-huong-dan-thi-hanh-luat-dau-tu-561-108155-article.html
- S3 — LuatVietnam, "Video: 4 điểm mới của Luật Đầu tư sửa đổi 2026" (27/10/2026) nêu Luật 24/2026/QH16
- S4 — `leg-qc-dau-tu/SKILL.md` (rà soát VBPL 13/08/2026): NQ 66.17/2026/NQ-CP"""
DT = [
    ("Luật Đầu tư 2025 và VB sửa đổi", [
        ("143/2025/QH15", "Luật Đầu tư 2025 (HL 01/03/2026, thay Luật Đầu tư 61/2020/QH14)", "S1,S2", "TY"),
        ("24/2026/QH16", "Luật Đầu tư sửa đổi 2026 (sửa Luật Đầu tư 2025 và các luật liên quan)", "S3", "TY"),
        ("61/2020/QH14", "Luật Đầu tư 2020 — đã bị thay từ 01/03/2026", "S1", "IT"),
    ]),
    ("Nghị định, nghị quyết hướng dẫn", [
        ("96/2026/NĐ-CP", "Quy định chi tiết, hướng dẫn thi hành Luật Đầu tư (HL 31/03/2026, thay NĐ 31/2021)", "S2", "TY"),
        ("66.17/2026/NQ-CP", "Cắt giảm ngành, nghề đầu tư kinh doanh có điều kiện (HL 01/07/2026)", "S4", "TY"),
        ("10/2026/NQ-CP", "Tiếp tục áp dụng VB quy định chi tiết các luật đã sửa đổi/thay thế (danh mục Luật Đầu tư)", "S1", "TK"),
        ("31/2021/NĐ-CP", "NĐ hướng dẫn Luật Đầu tư 2020 — đã bị NĐ 96/2026 thay (KHÔNG dùng)", "S1,S2", "TK"),
        ("19/2025/NĐ-CP", "Quy định chi tiết Luật Đầu tư về thủ tục đầu tư đặc biệt (tiếp tục áp dụng theo S1)", "S1", "IT"),
        ("182/2024/NĐ-CP", "Thành lập, quản lý, sử dụng Quỹ hỗ trợ đầu tư (tiếp tục áp dụng theo S1)", "S1", "TK"),
        ("29/2021/QĐ-TTg", "Ưu đãi đầu tư đặc biệt (tiếp tục áp dụng theo S1)", "S1", "IT"),
    ]),
]
DT_LUU_Y = """- Liên quan Vinatex: thủ tục chấp thuận chủ trương / cấp - điều chỉnh GCN đăng ký đầu tư cho dự án nhà máy
  sợi-dệt-nhuộm-may, ưu đãi đầu tư, đầu tư ra nước ngoài, góp vốn/mua cổ phần của NĐT nước ngoài.
- Quy trình thẩm định nội bộ ở `leg-qc-dau-tu` cần rà lại theo Luật 143/2025 + NĐ 96/2026 + Luật 24/2026.
- Luật 24/2026/QH16 (Luật Đầu tư sửa đổi) HL 01/03/2027; TVPL ghi NQ 66.17/2026/NQ-CP chỉ còn HL đến 28/02/2027.
- NĐ 31/2021: TVPL ghi hết HL 31/03/2026 (= ngày NĐ 96/2026 có HL) — S1 (12/03/2026) lập trước nên còn ghi áp dụng một phần.
- Danh mục mảng Đầu tư hiện mỏng (chỉ có S1–S4); Luật Đầu tư công, PPP, đầu tư ra nước ngoài chưa đưa vào."""

# ---------------------------------------------------------------------------------------------
TM_NGUON = """- S1 — TVPL, "Cập nhật Luật Thương mại 2026 và các văn bản hướng dẫn mới nhất còn hiệu lực" (09/02/2026) — https://thuvienphapluat.vn/phap-luat-doanh-nghiep/bai-viet/cap-nhat-luat-thuong-mai-2026-va-cac-van-ban-huong-dan-moi-nhat-con-hieu-luc-18898.html (trích bằng firecrawl, lưu `_nguon/trich_firecrawl_tvpl_20261028.json`)
- S2 — LuatVietnam, "Chính sách mới về xuất nhập khẩu có hiệu lực tháng 9/2026" (25/08/2026) — NĐ 292/2026/NĐ-CP hướng dẫn Luật Quản lý ngoại thương, HL 05/09/2026 (lưu `_nguon/xnk_luatvietnam_111850.html`)"""
TM = [
    ("Luật", [
        ("36/2005/QH11", "Luật Thương mại 2005 (đã được sửa đổi bởi Luật Quảng cáo sửa đổi 2025, Luật Quản lý ngoại thương 2017…)", "S1", "TY"),
        ("05/2017/QH14", "Luật Quản lý ngoại thương 2017", "S1,S2", "TY"),
        ("75/2025/QH15", "Luật Quảng cáo sửa đổi 2025 (sửa đổi Luật Thương mại)", "S1", "TK"),
        ("44/2019/QH14", "Luật Phòng, chống tác hại của rượu, bia 2019 (sửa đổi Luật Thương mại)", "S1", "IT"),
    ]),
    ("Mua bán hàng hóa, khuyến mại, xúc tiến thương mại, logistics", [
        ("81/2018/NĐ-CP", "Hướng dẫn Luật Thương mại về hoạt động xúc tiến thương mại (khuyến mại, hội chợ…)", "S1", "TY"),
        ("128/2024/NĐ-CP", "Sửa đổi NĐ 81/2018/NĐ-CP", "S1", "TY"),
        ("39/2025/TT-BCT", "Hạn mức tối đa về giá trị hàng hóa, dịch vụ dùng để khuyến mại", "S1", "TK"),
        ("342/2026/NĐ-CP", "Hoạt động mua bán hàng hóa và hoạt động liên quan của NĐT nước ngoài, tổ chức kinh tế có vốn ĐTNN (HL 18/10/2026, thay NĐ 09/2018)", "Agent", "TY"),
        ("09/2018/NĐ-CP", "NĐ cũ về mua bán hàng hóa của NĐT nước ngoài — hết HL 18/10/2026 (KHÔNG dùng)", "S1", "IT"),
        ("163/2017/NĐ-CP", "Kinh doanh dịch vụ logistics", "S1", "TK"),
        ("22/2017/NĐ-CP", "Hòa giải thương mại", "S1", "TK"),
        ("07/2016/NĐ-CP", "Văn phòng đại diện, chi nhánh của thương nhân nước ngoài tại Việt Nam", "S1", "TK"),
        ("158/2006/NĐ-CP", "Mua bán hàng hóa qua Sở giao dịch hàng hóa", "S1", "IT"),
        ("51/2018/NĐ-CP", "Sửa đổi NĐ 158/2006/NĐ-CP", "S1", "IT"),
        ("59/2006/NĐ-CP", "Hàng hóa, dịch vụ cấm kinh doanh, hạn chế kinh doanh, kinh doanh có điều kiện", "S1", "IT"),
        ("35/2006/NĐ-CP", "Nhượng quyền thương mại", "S1", "IT"),
        ("20/2006/NĐ-CP", "Kinh doanh dịch vụ giám định thương mại", "S1", "IT"),
        ("125/2014/NĐ-CP", "Sửa đổi quy định về dịch vụ giám định thương mại", "S1", "IT"),
        ("39/2007/NĐ-CP", "Cá nhân hoạt động thương mại", "S1", "IT"),
    ]),
    ("Thương mại điện tử", [
        ("248/2026/NĐ-CP", "Quy định chi tiết Luật Thương mại điện tử (HL 01/07/2026)", "Agent", "TK"),
        ("52/2013/NĐ-CP", "Thương mại điện tử — hết HL 01/07/2026 (KHÔNG dùng)", "S1", "IT"),
        ("85/2021/NĐ-CP", "Sửa đổi NĐ 52/2013/NĐ-CP — hết HL 01/07/2026, bị NĐ 248/2026 bãi bỏ (KHÔNG dùng)", "S1", "IT"),
    ]),
    ("Xử phạt, chất lượng hàng hóa, khác", [
        ("98/2020/NĐ-CP", "Xử phạt VPHC trong hoạt động thương mại, sản xuất, buôn bán hàng giả, hàng cấm, bảo vệ quyền lợi NTD", "S1", "TY"),
        ("24/2025/NĐ-CP", "Sửa đổi NĐ 98/2020/NĐ-CP", "S1", "TY"),
        ("37/2026/NĐ-CP", "Hướng dẫn Luật Chất lượng sản phẩm, hàng hóa", "S1", "TY"),
        ("146/2025/NĐ-CP", "Phân quyền, phân cấp trong lĩnh vực công nghiệp và thương mại", "S1", "TK"),
        ("01/2019/NQ-HĐTP", "Hướng dẫn áp dụng pháp luật về lãi, lãi suất, phạt vi phạm (tranh chấp hợp đồng)", "S1", "TK"),
        ("17/2022/NĐ-CP", "Sửa đổi các NĐ xử phạt VPHC lĩnh vực hóa chất, vật liệu nổ… (hóa chất nhuộm)", "S1", "TK"),
        ("17/2020/NĐ-CP", "Sửa đổi các NĐ về điều kiện đầu tư kinh doanh thuộc Bộ Công Thương", "S1", "IT"),
        ("08/2018/NĐ-CP", "Sửa đổi các NĐ về điều kiện kinh doanh thuộc Bộ Công Thương", "S1", "IT"),
    ]),
]
TM_LUU_Y = """- Liên quan Vinatex: hợp đồng mua bán hàng hóa / gia công (Luật Thương mại 2005 — phạt vi phạm ≤ 8%,
  bồi thường), khuyến mại hàng thời trang bán lẻ, xử phạt hàng giả/nhãn hàng hóa, chất lượng sản phẩm dệt may.
- S1 lập 09/02/2026 — trước khi NĐ 292/2026/NĐ-CP (HL 05/09/2026) hướng dẫn Luật Quản lý ngoại thương ra đời,
  nên S1 còn liệt kê NĐ 69/2018; xem danh mục XNK (`leg-hop-dong-xnk`).
- **NĐ 09/2018/NĐ-CP hết HL 18/10/2026, thay bằng NĐ 342/2026/NĐ-CP** (BH 03/09/2026) — áp dụng cho các công ty con/liên kết có vốn ĐTNN
  của Vinatex khi mua bán, phân phối, bán lẻ hàng hóa (Giấy phép kinh doanh: Điều 9 NĐ 342).
- Luật Thương mại điện tử mới (HL 01/7/2026) chưa đưa vào danh mục; NĐ 248/2026/NĐ-CP đã thêm
  — NĐ 248/2026 (TVPL: còn HL) bãi bỏ NĐ 52/2013 + NĐ 85/2021 từ 01/07/2026 → dùng NĐ 248/2026; sàn TMĐT phải
  xác thực điện tử danh tính người bán/người livestream bán hàng từ 01/01/2027."""

# ---------------------------------------------------------------------------------------------
XNK_NGUON = """- S1 — TVPL, "Luật Hải quan mới nhất 2026 và tổng hợp văn bản hướng dẫn Luật Hải quan đang có hiệu lực" (26/09/2026) — https://thuvienphapluat.vn/banan/tin-tuc/luat-hai-quan-moi-nhat-2026-va-tong-hop-van-ban-huong-dan-luat-hai-quan-dang-co-hieu-luc-53205.html (trích bằng firecrawl, lưu `_nguon/trich_firecrawl_tvpl_20261028.json`)
- S2 — LuatVietnam, "Chính sách mới về xuất nhập khẩu có hiệu lực tháng 9/2026" (25/08/2026) — https://luatvietnam.vn/linh-vuc-khac/chinh-sach-moi-ve-xuat-nhap-khau-co-hieu-luc-thang-9-2026-883-111850-article.html (lưu `_nguon/xnk_luatvietnam_111850.html`)
- S3 — Tổng cục Hải quan (customs.gov.vn), lấy ý kiến dự thảo hướng dẫn Luật 11/2026/QH16 (thông qua 23/8/2026); LuatVietnam: HL 01/03/2027
- Thuế XK/NK, biểu thuế FTA: xem `leg-qc-tai-chinh/references/thue_vbpl_luatvietnam_20261012.md` (Luật 107/2016/QH13, NĐ 134/2016, TT 38/2015, TT 39/2018 + 41 VB biểu thuế FTA)"""
XNK = [
    ("Luật Hải quan và VB hợp nhất", [
        ("54/2014/QH13", "Luật Hải quan 2014 (sửa đổi 2018, 2020, 2022, 2025, 2026)", "S1", "TY"),
        ("54/VBHN-VPQH", "Văn bản hợp nhất Luật Hải quan (23/3/2026)", "S1", "TY"),
        ("11/2026/QH16", "Luật sửa đổi, bổ sung một số điều của Luật Hải quan (HL 01/03/2027)", "S3", "TY"),
    ]),
    ("Thủ tục hải quan, kiểm tra, giám sát", [
        ("08/2015/NĐ-CP", "Quy định chi tiết, biện pháp thi hành Luật Hải quan về thủ tục, kiểm tra, giám sát, kiểm soát hải quan", "S1", "TY"),
        ("167/2025/NĐ-CP", "Sửa đổi NĐ 08/2015/NĐ-CP (HL 15/8/2025)", "S1", "TY"),
        ("169/2026/NĐ-CP", "Xử phạt VPHC trong lĩnh vực hải quan (HL 01/7/2026)", "S1", "TY"),
        ("33/2023/TT-BTC", "Xác định xuất xứ hàng hóa xuất khẩu, nhập khẩu", "S1", "TY"),
        ("124/2026/TT-BTC", "Bổ sung khoản 10 Điều 15 TT 33/2023/TT-BTC (HL 22/8/2026)", "S1", "TY"),
        ("31/2022/TT-BTC", "Danh mục hàng hóa xuất khẩu, nhập khẩu Việt Nam", "S1", "TY"),
        ("85/2026/TT-BTC", "Phân loại hàng hóa, phân tích để phân loại hàng hóa XNK (HL 15/9/2026)", "S2", "TY"),
        ("89/2016/TTLT-BTC-BCT", "Hướng dẫn thực hiện Cơ chế một cửa quốc gia", "S1", "TK"),
        ("83/2026/TT-BTC", "Tiêu chuẩn hoạt động đại lý làm thủ tục hải quan (HL 01/7/2026)", "S1", "TK"),
        ("79/2022/TT-BTC", "Sửa đổi, bổ sung VB QPPL lĩnh vực hải quan (HL 01/01/2023)", "S1", "TK"),
        ("2140/QĐ-BTC", "Công bố TTHC sửa đổi lĩnh vực hải quan — phân loại máy móc nguyên chiếc, tháo rời (HL 15/9/2026)", "S2", "TK"),
        ("102/2021/NĐ-CP", "Sửa đổi các NĐ xử phạt VPHC nhiều lĩnh vực (gồm hải quan)", "S1", "TK"),
        ("01/2015/NĐ-CP", "Phạm vi địa bàn hoạt động hải quan", "S1", "IT"),
        ("12/2018/NĐ-CP", "Sửa đổi NĐ 01/2015/NĐ-CP", "S1", "IT"),
        ("153/2026/NĐ-CP", "Sửa đổi NĐ 01/2015/NĐ-CP (HL 05/7/2026)", "S1", "IT"),
        ("203/2014/TT-BTC", "Xử lý hàng hóa tồn đọng trong địa bàn hoạt động hải quan", "S1", "IT"),
        ("78/2026/TT-BTC", "Sửa đổi TT 203/2014/TT-BTC (HL 01/7/2026)", "S1", "IT"),
        ("178/2015/TTLT-BTC-BNNPTNT-BTNMT-BYT", "Hướng dẫn Cơ chế một cửa quốc gia (một số Bộ)", "S1", "IT"),
        ("273/2026/NĐ-CP", "Kinh doanh hàng miễn thuế (HL 21/8/2026)", "S1", "IT"),
        ("02/2021/NĐ-CP", "Cờ truyền thống, biểu tượng hải quan", "S1", "IT"),
    ]),
    ("Quản lý ngoại thương (giấy phép, danh mục hàng hóa)", [
        ("292/2026/NĐ-CP", "Quy định chi tiết Luật Quản lý ngoại thương — danh mục cấm XNK, giấy phép, CFS, tạm nhập tái xuất, gia công (HL 05/9/2026)", "S2", "TY"),
        ("69/2018/NĐ-CP", "NĐ cũ hướng dẫn Luật Quản lý ngoại thương — hết HL 05/09/2026, thay bằng NĐ 292/2026 (KHÔNG dùng)", "Agent", "TK"),
        ("2040/QĐ-BCT", "Công bố TTHC lĩnh vực XNK của Bộ Công Thương (giấy phép gia công, CFS, tạm nhập tái xuất…) (HL 15/9/2026)", "S2", "TK"),
        ("41/2026/TT-BCT", "Danh mục phế liệu, hàng đã qua sử dụng tạm ngừng kinh doanh tạm nhập tái xuất, chuyển khẩu (05/9/2026–31/12/2029)", "S2", "IT"),
        ("42/2026/TT-BCT", "Danh mục chi tiết hàng hóa lưỡng dụng thuộc Bộ Công Thương (HL 12/9/2026)", "S2", "IT"),
    ]),
]
XNK_LUU_Y = """- Liên quan Vinatex: DN XK hàng may mặc, nhập bông/xơ/sợi/vải/NPL, gia công xuất khẩu, sản xuất xuất khẩu
  (loại hình SXXK, kiểm tra cơ sở sản xuất), xuất xứ hàng hóa để hưởng thuế FTA, phân loại mã HS chương 50–63.
- Luật Hải quan sửa đổi 11/2026/QH16 HL 01/03/2027 — NĐ/TT hướng dẫn đang lấy ý kiến (S3); đến đầu 2027 phải
  cập nhật lại danh mục này.
- NĐ 69/2018: TVPL ghi hết HL 05/09/2026 — đúng ngày NĐ 292/2026 có HL → dùng NĐ 292/2026."""

# ---------------------------------------------------------------------------------------------
TMQT_NGUON = """- KHÔNG có bài tổng hợp nguồn cho "thương mại quốc tế" — danh sách do **Agent đề xuất** 28/10/2026 theo nhu cầu
  DN dệt may xuất khẩu (xuất xứ FTA, phòng vệ thương mại). Số hiệu theo hiểu biết của Agent, CHƯA đối chiếu nguồn
  nào → phải tra TVPL từng VB trước khi dùng.
- Biểu thuế ưu đãi đặc biệt theo từng FTA: đã có 41 VB trong danh mục Thuế (`leg-qc-tai-chinh/references/thue_vbpl_luatvietnam_20261012.md`)."""
TMQT = [
    ("Khung chung", [
        ("05/2017/QH14", "Luật Quản lý ngoại thương (gồm phòng vệ thương mại, xuất xứ)", "Agent", "TY"),
        ("31/2018/NĐ-CP", "Quy định chi tiết Luật QLNT về xuất xứ hàng hóa", "Agent", "TY"),
        ("10/2018/NĐ-CP", "Quy định chi tiết Luật QLNT về các biện pháp phòng vệ thương mại", "Agent", "TK"),
        ("37/2019/TT-BCT", "Quy định chi tiết về các biện pháp phòng vệ thương mại", "Agent", "TK"),
        ("05/2018/TT-BCT", "Quy định về xuất xứ hàng hóa", "Agent", "TK"),
    ]),
    ("Quy tắc xuất xứ theo FTA (hàng dệt may — quy tắc 'từ vải trở đi'/'từ sợi trở đi')", [
        ("14/2026/TT-BCT", "Quy tắc xuất xứ trong EVFTA (HL 10/05/2026, thay TT 11/2020)", "Agent", "TY"),
        ("11/2020/TT-BCT", "Quy tắc xuất xứ EVFTA cũ — hết HL 10/05/2026 (KHÔNG dùng)", "Agent", "IT"),
        ("03/2019/TT-BCT", "Quy tắc xuất xứ trong CPTPP", "Agent", "TY"),
        ("02/2021/TT-BCT", "Quy tắc xuất xứ trong UKVFTA", "Agent", "TY"),
        ("05/2022/TT-BCT", "Quy tắc xuất xứ trong RCEP", "Agent", "TK"),
    ]),
]
TMQT_LUU_Y = """- Thị trường XK chính hàng dệt may Vinatex: Mỹ (không có FTA — chú ý phòng vệ thương mại, truy xuất nguồn gốc
  bông/UFLPA ngoài phạm vi VBPL Việt Nam), EU (EVFTA), Nhật/Canada/Úc (CPTPP), Anh (UKVFTA), Hàn (VKFTA), ASEAN/RCEP.
- Quy định nước nhập khẩu (EU CBAM, ESPR, UFLPA…) không phải VBPL Việt Nam — xem `vinatex-textile-intelligence`.
- Các TT quy tắc xuất xứ FTA thường được sửa đổi nhiều lần; khi tra TVPL phải lấy bản hợp nhất mới nhất."""


if __name__ == "__main__":
    xuat(SKILLS / "leg-cbtt" / "references" / "chung_khoan_vbpl_20261028.md",
         "Danh mục VBPL lĩnh vực CHỨNG KHOÁN (công ty đại chúng, CBTT, chào bán)", CK_NGUON, CK, CK_LUU_Y)
    xuat(SKILLS / "leg-qc-dau-tu" / "references" / "dau_tu_vbpl_20261028.md",
         "Danh mục VBPL lĩnh vực ĐẦU TƯ (Luật Đầu tư 2025)", DT_NGUON, DT, DT_LUU_Y)
    xuat(SKILLS / "leg-hop-dong" / "references" / "thuong_mai_vbpl_20261028.md",
         "Danh mục VBPL lĩnh vực THƯƠNG MẠI (Luật Thương mại 2005)", TM_NGUON, TM, TM_LUU_Y)
    xuat(SKILLS / "leg-hop-dong-xnk" / "references" / "xnk_hai_quan_vbpl_20261028.md",
         "Danh mục VBPL lĩnh vực XUẤT NHẬP KHẨU — HẢI QUAN", XNK_NGUON, XNK, XNK_LUU_Y)
    xuat(SKILLS / "leg-hop-dong-xnk" / "references" / "tmqt_vbpl_de_xuat_20261028.md",
         "Danh mục VBPL THƯƠNG MẠI QUỐC TẾ (xuất xứ FTA, phòng vệ thương mại) — ĐỀ XUẤT, CHỜ XÁC MINH",
         TMQT_NGUON, TMQT, TMQT_LUU_Y)
