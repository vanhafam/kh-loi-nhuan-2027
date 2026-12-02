"""Sinh danh mục VBPL hiện hành (Thuế, Kế toán, Xây dựng, Tài chính DN) cho Agent Leg.

Nguồn danh sách: LuatVietnam (Tier D) — file gốc lưu ở _nguon/. Trạng thái hiệu lực chỉ ghi khi đã
xác minh trên thuvienphapluat.vn (dict XAC_MINH); văn bản khác ghi "chưa xác minh".
Mức liên quan Vinatex do Agent đánh giá (DN dệt-sợi-nhuộm-may), không phải của nguồn.

Chạy:  python -I build_vbpl_ref.py           (ghi 4 file .md cạnh script + 1 file sang leg-qc-dau-tu)
"""
import sys, re, datetime, html as H
from html.parser import HTMLParser
from pathlib import Path
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
NGUON = HERE / "_nguon"
DAU_TU_REF = HERE.parent.parent / "leg-qc-dau-tu" / "references"

# ---------------------------------------------------------------------------------------------
# Trạng thái đã xác minh trên thuvienphapluat.vn (tài khoản trả phí). Khoá = số hiệu nguyên văn.
# Giá trị = "Ban hành … · Hiệu lực … · <Tình trạng TVPL> (ngày tra)". Chỉ ghi điều đã thấy trên TVPL.
# Tra ngày 28/10/2026: (ban hành, hiệu lực, tình trạng nguyên văn TVPL).
_TRA = """
09/2026/QH16|24/04/2026|24/04/2026|Còn hiệu lực
109/2025/QH15|10/12/2025|01/07/2026|Còn hiệu lực
149/2025/QH15|11/12/2025|01/01/2026|Còn hiệu lực
108/2025/QH15|10/12/2025|01/07/2026|Còn hiệu lực
67/2025/QH15|14/06/2025|01/10/2025|Còn hiệu lực
48/2024/QH15|26/11/2024|01/07/2025|Còn hiệu lực
107/2016/QH13|06/04/2016|01/09/2016|Còn hiệu lực
56/2024/QH15|29/11/2024|01/01/2025|Còn hiệu lực
291/2026/NĐ-CP|21/07/2026|21/07/2026|Còn hiệu lực
255/2026/NĐ-CP|30/06/2026|01/07/2026|Còn hiệu lực
252/2026/NĐ-CP|30/06/2026|01/07/2026|Còn hiệu lực
254/2026/NĐ-CP|30/06/2026|01/07/2026|Còn hiệu lực
253/2026/NĐ-CP|30/06/2026|01/07/2026|Còn hiệu lực
245/2026/NĐ-CP|27/06/2026|27/06/2026|Còn hiệu lực đến: 30/12/2026
320/2025/NĐ-CP|15/12/2025|15/12/2025|Còn hiệu lực
310/2025/NĐ-CP|02/12/2025|16/01/2026|Còn hiệu lực
181/2025/NĐ-CP|01/07/2025|01/07/2025|Còn hiệu lực
359/2025/NĐ-CP|31/12/2025|01/01/2026|Còn hiệu lực
144/2026/NĐ-CP|05/05/2026|20/06/2026|Còn hiệu lực
182/2025/NĐ-CP|01/07/2025|01/07/2025|Còn hiệu lực
174/2025/NĐ-CP|30/06/2025|01/07/2025|Còn hiệu lực đến: 31/12/2026
125/2020/NĐ-CP|19/10/2020|05/12/2020|Còn hiệu lực
134/2016/NĐ-CP|01/09/2016|01/09/2016|Còn hiệu lực
18/2021/NĐ-CP|11/03/2021|25/04/2021|Còn hiệu lực
41/2022/NĐ-CP|20/06/2022|20/06/2022|Còn hiệu lực
123/2020/NĐ-CP|19/10/2020|01/07/2022|Hết hiệu lực: 01/07/2026
26/2023/NĐ-CP|31/05/2023|15/07/2023|Còn hiệu lực
89/2026/TT-BTC|30/06/2026|01/07/2026|Còn hiệu lực
90/2026/TT-BTC|30/06/2026|01/07/2026|Còn hiệu lực
91/2026/TT-BTC|30/06/2026|01/07/2026|Còn hiệu lực
94/2026/TT-BTC|01/07/2026|01/07/2026|Còn hiệu lực
86/2026/TT-BTC|30/06/2026|01/07/2026|Còn hiệu lực
87/2026/TT-BTC|30/06/2026|01/07/2026|Còn hiệu lực
20/2026/TT-BTC|12/03/2026|12/03/2026|Còn hiệu lực
21/2026/TT-BTC|17/03/2026|17/03/2026|Hết hiệu lực: 01/07/2026
32/2026/TT-BTC|27/03/2026|27/03/2026|Còn hiệu lực
69/2025/TT-BTC|01/07/2025|01/07/2025|Còn hiệu lực
40/2025/TT-BTC|13/06/2025|01/07/2025|Còn hiệu lực
121/2025/TT-BTC|18/12/2025|01/02/2026|Còn hiệu lực
38/2015/TT-BTC|25/03/2015|01/04/2015|Còn hiệu lực
39/2018/TT-BTC|20/04/2018|05/06/2018|Còn hiệu lực
80/2021/TT-BTC|29/09/2021|01/01/2022|Hết hiệu lực: 01/07/2026
78/2014/TT-BTC|18/06/2014|02/08/2014|Hết hiệu lực: 12/03/2026
88/2015/QH13|20/11/2015|01/01/2017|Còn hiệu lực
174/2016/NĐ-CP|30/12/2016|01/01/2017|Còn hiệu lực
41/2018/NĐ-CP|12/03/2018|01/05/2018|Còn hiệu lực
99/2025/TT-BTC|27/10/2025|01/01/2026|Còn hiệu lực
05/2019/NĐ-CP|22/01/2019|01/04/2019|Còn hiệu lực
102/2021/NĐ-CP|16/11/2021|01/01/2022|Còn hiệu lực
133/2016/TT-BTC|26/08/2016|01/01/2017|Còn hiệu lực
118/2026/TT-BTC|18/08/2026|01/01/2027|Chưa có hiệu lực
135/2025/QH15|10/12/2025|01/07/2026|Còn hiệu lực
217/2026/NĐ-CP|19/06/2026|01/07/2026|Còn hiệu lực
212/2026/NĐ-CP|17/06/2026|01/07/2026|Còn hiệu lực
207/2026/NĐ-CP|15/06/2026|01/07/2026|Còn hiệu lực
210/2026/NĐ-CP|15/06/2026|01/07/2026|Còn hiệu lực
206/2026/NĐ-CP|15/06/2026|01/07/2026|Còn hiệu lực
193/2026/NĐ-CP|01/06/2026|01/07/2026|Còn hiệu lực
220/2026/NĐ-CP|22/06/2026|01/07/2026|Còn hiệu lực
32/2026/TT-BXD|22/06/2026|01/07/2026|Còn hiệu lực
34/2026/TT-BXD|25/06/2026|01/07/2026|Còn hiệu lực
36/2026/TT-BXD|26/06/2026|01/07/2026|Còn hiệu lực
40/2026/TT-BXD|26/06/2026|01/07/2026|Còn hiệu lực
1040/QĐ-BXD|26/06/2026|01/07/2026|Còn hiệu lực
59/2020/QH14|17/06/2020|01/01/2021|Còn hiệu lực
76/2025/QH15|17/06/2025|01/07/2025|Còn hiệu lực
47/2021/NĐ-CP|01/04/2021|01/04/2021|Còn hiệu lực
168/2025/NĐ-CP|30/06/2025|01/07/2025|Còn hiệu lực
68/2025/QH15|14/06/2025|01/08/2025|Còn hiệu lực
91/2015/NĐ-CP|13/10/2015|01/12/2015|Hết hiệu lực: 01/01/2026
45/2013/TT-BTC|25/04/2013|10/06/2013|Còn hiệu lực
48/2019/TT-BTC|08/08/2019|10/10/2019|Còn hiệu lực
16/2023/QH15|19/06/2023|01/07/2024|Còn hiệu lực
153/2020/NĐ-CP|31/12/2020|01/01/2021|Hết hiệu lực: 05/06/2026
200/2026/NĐ-CP|05/06/2026|05/06/2026|Còn hiệu lực
138/2026/TT-BTC|25/09/2026|01/10/2026|Còn hiệu lực
219/2013/NĐ-CP|26/12/2013|15/02/2014|Còn hiệu lực
28/2005/PL-UBTVQH11|13/12/2005|01/06/2006|Còn hiệu lực
52/2024/NĐ-CP|15/05/2024|01/07/2024|Còn hiệu lực
54/2019/QH14|26/11/2019|01/01/2021|Còn hiệu lực
155/2020/NĐ-CP|31/12/2020|01/01/2021|Còn hiệu lực
245/2025/NĐ-CP|11/09/2025|11/09/2025|Còn hiệu lực
156/2020/NĐ-CP|31/12/2020|01/01/2021|Còn hiệu lực
128/2021/NĐ-CP|30/12/2021|01/01/2022|Còn hiệu lực
306/2025/NĐ-CP|25/11/2025|09/01/2026|Còn hiệu lực
96/2020/TT-BTC|16/11/2020|01/01/2021|Còn hiệu lực
68/2024/TT-BTC|18/09/2024|02/11/2024|Còn hiệu lực
18/2025/TT-BTC|26/04/2025|05/05/2025|Còn hiệu lực
08/2026/TT-BTC|03/02/2026|03/02/2026|Còn hiệu lực
116/2020/TT-BTC|31/12/2020|15/02/2021|Còn hiệu lực
118/2020/TT-BTC|31/12/2020|15/02/2021|Còn hiệu lực
115/2025/TT-BTC|15/12/2025|28/01/2026|Còn hiệu lực
19/2025/TT-BTC|05/05/2025|05/05/2025|Còn hiệu lực
120/2020/TT-BTC|31/12/2020|15/02/2021|Còn hiệu lực
51/2021/TT-BTC|30/06/2021|16/08/2021|Còn hiệu lực
20/2025/TT-BTC|05/05/2025|20/06/2025|Còn hiệu lực
143/2025/QH15|11/12/2025|01/03/2026|Còn hiệu lực
24/2026/QH16|24/08/2026|01/03/2027|Chưa có hiệu lực
96/2026/NĐ-CP|31/03/2026|31/03/2026|Còn hiệu lực
66.17/2026/NQ-CP|15/05/2026|01/07/2026|Còn hiệu lực đến: 28/02/2027
36/2005/QH11|14/06/2005|01/01/2006|Còn hiệu lực
05/2017/QH14|12/06/2017|01/01/2018|Còn hiệu lực
81/2018/NĐ-CP|22/05/2018|15/07/2018|Còn hiệu lực
128/2024/NĐ-CP|10/10/2024|01/12/2024|Còn hiệu lực
09/2018/NĐ-CP|15/01/2018|15/01/2018|Hết hiệu lực: 18/10/2026
98/2020/NĐ-CP|26/08/2020|15/10/2020|Còn hiệu lực
24/2025/NĐ-CP|21/02/2025|21/02/2025|Còn hiệu lực
37/2026/NĐ-CP|23/01/2026|23/01/2026|Còn hiệu lực
54/2014/QH13|23/06/2014|01/01/2015|Còn hiệu lực
54/VBHN-VPQH|23/03/2026||Còn hiệu lực
11/2026/QH16|23/08/2026|01/03/2027|Chưa có hiệu lực
08/2015/NĐ-CP|21/01/2015|15/03/2015|Còn hiệu lực
167/2025/NĐ-CP|30/06/2025|15/08/2025|Còn hiệu lực
169/2026/NĐ-CP|15/05/2026|01/07/2026|Còn hiệu lực
33/2023/TT-BTC|31/05/2023|15/07/2023|Còn hiệu lực
124/2026/TT-BTC|22/08/2026|22/08/2026|Còn hiệu lực
31/2022/TT-BTC|08/06/2022|30/12/2022|Còn hiệu lực
85/2026/TT-BTC|30/06/2026|15/09/2026|Còn hiệu lực
292/2026/NĐ-CP|22/07/2026|05/09/2026|Còn hiệu lực
31/2018/NĐ-CP|08/03/2018|08/03/2018|Còn hiệu lực
11/2020/TT-BCT|15/06/2020|01/08/2020|Hết hiệu lực: 10/05/2026
14/2026/TT-BCT|25/03/2026|10/05/2026|Còn hiệu lực
03/2019/TT-BCT|22/01/2019|08/03/2019|Còn hiệu lực
02/2021/TT-BCT|11/06/2021|27/06/2021|Còn hiệu lực
69/2018/NĐ-CP|15/05/2018|15/05/2018|Hết hiệu lực: 05/09/2026
52/2013/NĐ-CP|16/05/2013|01/07/2013|Hết hiệu lực: 01/07/2026
31/2021/NĐ-CP|26/03/2021|26/03/2021|Hết hiệu lực: 31/03/2026
"""
XAC_MINH = {}
for _d in _TRA.strip().splitlines():
    _so, _bh, _hl, _tt = _d.split("|")
    _dau = "⛔ " if _tt.startswith("Hết") else ("⏳ " if _tt.startswith("Chưa") or "đến:" in _tt else "")
    XAC_MINH[_so] = f"BH {_bh} · HL {_hl} · {_dau}{_tt} (TVPL 28/10/2026)"
# Ghi chú riêng (đè lên kết quả tra)
XAC_MINH["200/2014/TT-BTC"] = ("BH 22/12/2014 · HL 05/02/2015 · ⛔ Bị TT 99/2025 thay thế từ 01/01/2026, TRỪ một số điểm/khoản "
                               "TT 99 Điều 31 khoản 2 liệt kê (Điều 38, 40, 45, 47, 54, 57, 62, 63, 67, 71, 74, 77, 92, 93, 94…) "
                               "\"vẫn tiếp tục thực hiện cho đến khi có văn bản thay thế\" → TVPL ghi \"Còn hiệu lực\" "
                               "vì còn hiệu lực một phần (đọc toàn văn TT 99 trên TVPL 28/10/2026)")
XAC_MINH["12/2022/TT-NHNN"] = ("BH 30/09/2022 · Còn hiệu lực (TVPL 28/10/2026) — đã sửa đổi bởi TT 80/2025/TT-NHNN "
                               "(BH 31/12/2025, còn hiệu lực)")
XAC_MINH["09/2018/NĐ-CP"] += " — bị NĐ 342/2026/NĐ-CP thay thế hoàn toàn từ 18/10/2026"
XAC_MINH["342/2026/NĐ-CP"] = ("BH 03/09/2026 · HL 18/10/2026 · thay NĐ 09/2018 · TVPL 29/10/2026: Còn hiệu lực")
XAC_MINH["248/2026/NĐ-CP"] = ("BH 30/06/2026 · HL 01/07/2026 · hướng dẫn Luật Thương mại điện tử · TVPL 29/10/2026: Còn hiệu lực · Điều hiệu lực khoản 3 bãi bỏ NĐ 52/2013 và NĐ 85/2021; khoản 2: xác thực điện tử danh tính người bán/người livestream bán hàng từ 01/01/2027")
XAC_MINH["85/2021/NĐ-CP"] = "Hết HL 01/07/2026 — bị NĐ 248/2026/NĐ-CP bãi bỏ (cùng NĐ 52/2013)"
XAC_MINH["11/2020/TT-BCT"] += " — thay bằng TT 14/2026/TT-BCT (quy tắc xuất xứ EVFTA, HL 10/05/2026)"
XAC_MINH["69/2018/NĐ-CP"] += " — trùng ngày HL của NĐ 292/2026/NĐ-CP (hướng dẫn Luật QLNT)"
XAC_MINH["52/2013/NĐ-CP"] += " — bị NĐ 248/2026/NĐ-CP (hướng dẫn Luật TMĐT) bãi bỏ từ 01/07/2026"
XAC_MINH["31/2021/NĐ-CP"] += " — trùng ngày HL của NĐ 96/2026/NĐ-CP (thay thế)"
XAC_MINH["54/VBHN-VPQH"] = "BH 23/03/2026 · VB hợp nhất, Còn hiệu lực (TVPL 28/10/2026)"
XAC_MINH["153/2020/NĐ-CP"] += (" — VB cùng chủ đề mới: NĐ 200/2026/NĐ-CP (BH/HL 05/06/2026, đúng ngày NĐ 153 hết HL) "
                               "+ TT 138/2026/TT-BTC hướng dẫn (HL 01/10/2026)")
XAC_MINH["41/2022/NĐ-CP"] += " — nhưng NĐ 123/2020 mà nó sửa đã hết HL 01/07/2026 → thực tế không còn áp dụng"

def trang_thai(so_hieu):
    for k, v in XAC_MINH.items():
        if so_hieu and k.upper() == so_hieu.strip().upper():
            return v
    return "chưa xác minh"

# ---------------------------------------------------------------------------------------------
# Mức liên quan: (từ khoá trong tên VB) — xét theo thứ tự: số hiệu trọng yếu > ít liên quan > trọng yếu.
# Phạm vi hẹp (xét trước): VB chỉ dành cho đối tượng/ngành khác DN dệt may
THUE_HEP = ["hộ kinh doanh", "cá nhân kinh doanh", "xổ số", "casino", "trò chơi điện tử", "dầu khí",
            "hàng miễn thuế", "kinh doanh hàng miễn thuế", "thuế tài nguyên", "khoáng sản", "thuốc lá",
            "rượu", "tàu bay", "ngân hàng chính sách", "trái phiếu chính phủ", "kho bạc", "xăng, dầu",
            "xăng dầu", "nông sản", "thủy sản", "dầu thô", "ô tô", "xe máy", "chứng khoán phái sinh"]
# Trọng yếu = danh sách số hiệu Agent chọn tay (luật thuế chính + NĐ/TT hướng dẫn hiện hành áp dụng cho
# DN sản xuất XK: TNDN, GTGT, TNCN khấu trừ cho NLĐ, QLT, hóa đơn, xử phạt, GDLK, thuế XNK).
THUE_TY = ["09/2026/QH16", "109/2025/QH15", "149/2025/QH15", "108/2025/QH15", "67/2025/QH15",
           "48/2024/QH15", "107/2016/QH13", "56/2024/QH15",
           "291/2026/NĐ-CP", "255/2026/NĐ-CP", "252/2026/NĐ-CP", "254/2026/NĐ-CP", "253/2026/NĐ-CP",
           "245/2026/NĐ-CP", "320/2025/NĐ-CP", "310/2025/NĐ-CP", "181/2025/NĐ-CP", "359/2025/NĐ-CP",
           "144/2026/NĐ-CP", "182/2025/NĐ-CP", "174/2025/NĐ-CP", "125/2020/NĐ-CP", "134/2016/NĐ-CP",
           "18/2021/NĐ-CP", "123/2020/NĐ-CP", "26/2023/NĐ-CP",
           "89/2026/TT-BTC", "90/2026/TT-BTC", "91/2026/TT-BTC", "94/2026/TT-BTC", "86/2026/TT-BTC",
           "87/2026/TT-BTC", "20/2026/TT-BTC", "21/2026/TT-BTC", "32/2026/TT-BTC", "69/2025/TT-BTC",
           "40/2025/TT-BTC", "121/2025/TT-BTC", "38/2015/TT-BTC", "39/2018/TT-BTC"]
THUE_IT = ["tiêu thụ đặc biệt", "bảo vệ môi trường", "nông nghiệp", "lệ phí trước bạ", "lệ phí môn bài"]
THUE_FTA = ["ưu đãi đặc biệt", "hiệp định", "thỏa thuận thúc đẩy", "xuất xứ"]

KT_TY = ["88/2015/QH13", "174/2016/NĐ-CP", "41/2018/NĐ-CP", "99/2025/TT-BTC", "05/2019/NĐ-CP",
         "102/2021/NĐ-CP", "56/2024/QH15"]
KT_IT = ["140/2026/NĐ-CP", "152/2025/TT-BTC", "108/2025/TT-BTC", "101/2025/TT-BTC", "71/2024/TT-BTC",
         "24/2024/TT-BTC", "19/2020/TT-BTC", "31/2019/TT-NHNN", "89/2019/TT-BTC", "05/2019/TT-BTC",
         "77/2017/TT-BTC", "58/2026/TT-BTC", "296/2016/TT-BTC", "297/2016/TT-BTC", "292/2016/TT-BTC",
         "271/2016/TT-BTC", "91/2017/TT-BTC", "09/2021/TT-BTC", "23/2024/TT-BTC", "286/QĐ-BTC"]

XD_TY = ["135/2025/QH15", "217/2026/NĐ-CP", "212/2026/NĐ-CP", "207/2026/NĐ-CP", "210/2026/NĐ-CP",
         "206/2026/NĐ-CP", "193/2026/NĐ-CP", "220/2026/NĐ-CP", "32/2026/TT-BXD", "34/2026/TT-BXD",
         "36/2026/TT-BXD", "1040/QĐ-BXD", "40/2026/TT-BXD"]
XD_IT = ["205/2026/NĐ-CP", "60/2026/TT-BCA", "21/2026/TT-BXD", "975/QĐ-BXD", "66.18/2026/NQ-CP"]

def muc_theo_so(so, ty, it):
    s = (so or "").upper()
    if any(k.upper() == s for k in ty): return "**Trọng yếu**"
    if any(k.upper() == s for k in it): return "Ít liên quan"
    return "Tham khảo"

def muc_thue(ten, so):
    t = ten.lower()
    if (so or "").upper() in {k.upper() for k in THUE_TY}: return "**Trọng yếu**"
    if any(k in t for k in THUE_HEP) or any(k in t for k in THUE_IT): return "Ít liên quan"
    if any(k in t for k in THUE_FTA): return "Tham khảo — biểu thuế/xuất xứ FTA (XNK)"
    m = re.search(r"/((?:19|20)\d\d)/", so or "")
    if not m or int(m.group(1)) < 2010: return "Tham khảo — VB cũ (nguồn vẫn liệt kê)"
    return "Tham khảo"

def ngay(v):
    if isinstance(v, datetime.datetime): return v.strftime("%d/%m/%Y")
    return str(v).strip() if v else ""

def sach(s):
    return re.sub(r"\s+", " ", H.unescape(str(s))).strip().replace("|", "/")

def ghi(path, text):
    path.write_text(text, encoding="utf-8", newline="\r\n")
    print("ghi", path)

BANG = ("| TT | Văn bản (nguyên văn nguồn) | Số hiệu | Ngày BH | Trạng thái (TVPL) | Mức liên quan Vinatex |\n"
        "|----|----------------------------|---------|---------|-------------------|-----------------------|")

CACH_DUNG = """**Cách dùng:**
- Đây là DANH MỤC tham chiếu, chưa phải căn cứ pháp lý. Trước khi trích Điều/khoản cho case cụ thể
  phải chạy `leg-search-vbpl` (Tier A) xác minh 4 điểm: ngày hiệu lực, trạng thái, văn bản thay thế,
  bản hợp nhất. Cột "Trạng thái (TVPL)" chỉ có giá trị khi đã ghi ngày tra; "chưa xác minh" = chưa tra.
- Cột "Mức liên quan Vinatex" do Agent đánh giá theo đặc thù DN dệt-sợi-nhuộm-may (DN sản xuất XK,
  gia công, nhập NPL, đầu tư nhà xưởng) — không phải của nguồn.
- Cập nhật lại: thay file trong `leg-qc-tai-chinh/references/_nguon/`, khai trạng thái mới vào dict
  `XAC_MINH` trong `build_vbpl_ref.py`, chạy `python -I build_vbpl_ref.py`.
"""

# ---------------------------------------------------------------------------------------------
def thue():
    wb = openpyxl.load_workbook(NGUON / "thue_luatvietnam_20261012.xlsx")
    out, total, dem = [], 0, {}
    for ws in wb.worksheets:
        out.append(f"\n## {ws.title.strip()}\n\n{BANG}")
        for r in ws.iter_rows(min_row=3, values_only=True):
            stt, ten, so, nbh, link = (list(r) + [None] * 5)[:5]
            if not isinstance(stt, (int, float)) or not ten: continue
            ten = sach(ten); so = sach(so or "")
            m = muc_thue(ten, so); dem[m] = dem.get(m, 0) + 1
            cell = f"[{ten}]({link})" if link else ten
            out.append(f"| {int(stt)} | {cell} | {so} | {ngay(nbh)} | {trang_thai(so)} | {m} |")
            total += 1
    tom_tat = " · ".join(f"{k.strip('*')} {v}" for k, v in sorted(dem.items()))
    head = f"""# Danh mục VBPL lĩnh vực THUẾ — LuatVietnam (cập nhật tới 12/10/2026)

**Nguồn (Tier D):** file "Danh sách văn bản quy phạm pháp luật về thuế" của LuatVietnam, tải ngày
28/10/2026: https://static3.luatvietnam.vn/uploaded/others/2026/10/12/dsvbqp-thue-14h121026-154618.xlsx
(bản lưu: `_nguon/thue_luatvietnam_20261012.xlsx`, 4 sheet Luật / Nghị định / Thông tư / Khác).

**Tổng: {total} văn bản** — {tom_tat}
(Trọng yếu = danh sách số hiệu Agent chọn tay `THUE_TY`; còn lại phân loại theo từ khoá tên VB).

{CACH_DUNG}
## ⚠️ Lưu ý
- **Đã tra TVPL 28/10/2026 (39/39 VB trọng yếu + VB cũ liên quan):** TT 78/2014/TT-BTC (TNDN) hết HL 12/03/2026;
  TT 80/2021/TT-BTC (hướng dẫn QLT) và **NĐ 123/2020/NĐ-CP (hóa đơn, chứng từ) hết HL 01/07/2026** — cùng ngày
  Luật QLT 2025 + NĐ 252/254/2026 + TT 89/91/2026 có hiệu lực. TT 21/2026/TT-BTC (17/03/2026) cũng hết HL 01/07/2026.
  Nguồn không liệt kê các VB này là đúng. NĐ 245/2026 (gia hạn nộp thuế) chỉ còn HL đến 30/12/2026; NĐ 174/2025
  (giảm thuế GTGT) đến 31/12/2026.
- Nguồn vẫn liệt kê NĐ 41/2022/NĐ-CP (sửa NĐ 123/2020) — TVPL ghi "Còn hiệu lực" nhưng VB nó sửa đã hết HL.
- Chưa tra: NĐ 218/2013, NĐ 132/2020 (GDLK — nay NĐ 255/2026), NĐ 126/2020 (QLT) — nguồn không liệt kê.
- Nhiều VB cũ (trước 2010, chuyên ngành khác) vẫn có trong nguồn — gắn "VB cũ (nguồn vẫn liệt kê)",
  không đồng nghĩa còn áp dụng.
- Luật Thuế XNK 2016 và các VB hải quan nằm rải rác ở sheet "Khác"/"Thông tư" — danh mục XNK riêng sẽ bổ sung sau.
"""
    ghi(HERE / "thue_vbpl_luatvietnam_20261012.md", head + "\n".join(out) + "\n")

# ---------------------------------------------------------------------------------------------
class Bang(HTMLParser):
    """Lấy các dòng bảng: list các ô, mỗi ô = (text, link đầu tiên)."""
    def __init__(self):
        super().__init__(); self.rows = []; self.row = None; self.cell = None; self.link = None
    def handle_starttag(self, tag, a):
        if tag == "tr": self.row = []
        elif tag == "td" and self.row is not None: self.cell = []; self.link = None
        elif tag == "a" and self.cell is not None and self.link is None: self.link = dict(a).get("href")
    def handle_endtag(self, tag):
        if tag == "td" and self.cell is not None:
            self.row.append((sach("".join(self.cell)), self.link)); self.cell = None
        elif tag == "tr" and self.row is not None:
            if self.row: self.rows.append(self.row)
            self.row = None
    def handle_data(self, d):
        if self.cell is not None: self.cell.append(d)

def doc_bang(file):
    p = Bang(); p.feed((NGUON / file).read_text(encoding="utf-8")); return p.rows

def so_hieu_tu_ten(ten):
    m = re.search(r"(\d+(?:\.\d+)?/(?:\d{4}/)?[A-ZĐ0-9\-]+)", ten)
    return m.group(1) if m else ""

def ke_toan():
    rows = doc_bang("ke_toan_luatvietnam_113327.html")
    out = [BANG]; total = 0
    for r in rows:
        if len(r) == 1 and r[0][0]:                      # dòng nhóm: Nghị định / Thông tư / Quyết định
            out.append(f"| | **{r[0][0]}** | | | | |"); continue
        if len(r) < 4 or not r[0][0].isdigit(): continue
        (stt, _), (ten, link), (nbh, _), (nhl, _) = r[:4]
        so = so_hieu_tu_ten(ten)
        cell = f"[{ten}]({link})" if link else ten
        out.append(f"| {stt} | {cell} | {so} | {nbh} (HL theo nguồn: {nhl}) | {trang_thai(so)} | {muc_theo_so(so, KT_TY, KT_IT)} |")
        total += 1
    head = f"""# Danh mục VBPL lĩnh vực KẾ TOÁN — LuatVietnam (bài ngày 06/10/2026)

**Nguồn (Tier D):** bài "Luật Kế toán mới nhất và văn bản hướng dẫn" —
https://luatvietnam.vn/linh-vuc-khac/luat-ke-toan-moi-nhat-va-van-ban-huong-dan-883-113327-article.html
(bản lưu `_nguon/ke_toan_luatvietnam_113327.html`, tải 28/10/2026).

**Luật gốc:** Luật Kế toán 2015, số 88/2015/QH13 (hiệu lực 01/01/2017) — **Trọng yếu**; được sửa đổi bởi
Luật Quản lý thuế 2025 (108/2025/QH15), Luật 56/2024/QH15 (sửa 9 luật), Luật Quản lý thuế 2019 (38/2019/QH14).
Trạng thái: {trang_thai('88/2015/QH13')}.

**Tổng: {total} văn bản hướng dẫn** (bảng dưới, nguyên văn nguồn; ngày hiệu lực là theo nguồn, chưa đối chiếu TVPL).

{CACH_DUNG}
## ⚠️ Lưu ý cho Vinatex
- **Chế độ kế toán DN áp dụng từ 01/01/2026 là TT 99/2025/TT-BTC** (thay TT 200/2014/TT-BTC theo nguồn).
  Đã đọc TT 99 Điều 31 trên TVPL 28/10/2026: TT 99 thay TT 200/2014 từ 01/01/2026, nhưng khoản 2 giữ lại
  một số điểm/khoản của TT 200 (các Điều 38, 40, 45, 47, 54, 57, 62, 63, 67, 71, 74, 77, 92, 93, 94…) cho tới khi
  có VB thay thế — vì vậy TVPL vẫn ghi TT 200 "Còn hiệu lực" (một phần). Hệ thống file BCTC Vinatex đã dùng
  mẫu TT99 (`bctc-tt99-quarterly`).
- Nguồn không liệt kê TT 200/2014; TT 133/2016 (DNNVV) vẫn có trong danh sách.
- Ngoài danh mục: TT 118/2026/TT-BTC về áp dụng IFRS tại Việt Nam — TVPL: ban hành 18/08/2026,
  **hiệu lực 01/01/2027** (chưa có hiệu lực tại 28/10/2026); nội dung chưa đọc.

"""
    ghi(HERE / "ke_toan_vbpl_luatvietnam_20261006.md", head + "\n".join(out) + "\n")

def xay_dung():
    rows = doc_bang("xay_dung_luatvietnam_109884.html")
    out = [BANG]; total = 0
    for r in rows:
        if len(r) < 4 or not r[0][0].isdigit(): continue
        (stt, _), (ten, link), (so, _), (nbh, _) = r[:4]
        cell = f"[{ten}]({link})" if link else ten
        out.append(f"| {stt} | {cell} | {so} | {nbh} | {trang_thai(so)} | {muc_theo_so(so, XD_TY, XD_IT)} |")
        total += 1
    head = f"""# Danh mục VBPL lĩnh vực XÂY DỰNG — LuatVietnam (văn bản có hiệu lực từ 01/7/2026)

**Nguồn (Tier D):** bài "Danh sách văn bản về xây dựng có hiệu lực từ 01/7/2026" (29/06/2026) —
https://luatvietnam.vn/linh-vuc-khac/danh-sach-van-ban-ve-xay-dung-co-hieu-luc-tu-01-7-2026-883-109884-article.html
(bản lưu `leg-qc-tai-chinh/references/_nguon/xay_dung_luatvietnam_109884.html`, tải 28/10/2026).

**Tổng: {total} văn bản** — bộ VB hướng dẫn Luật Xây dựng 2025 (135/2025/QH15).

{CACH_DUNG}
## ⚠️ Lưu ý cho Vinatex
- Phạm vi liên quan: DN là **chủ đầu tư** nhà xưởng/kho/hạ tầng KCN (quản lý dự án, chi phí, hợp đồng,
  chất lượng – bảo trì, quyết toán vốn, bảo hiểm cháy nổ & bảo hiểm công trình bắt buộc).
- Theo nguồn, các NĐ mới thay NĐ cũ (chưa xác minh trên TVPL): NĐ 217/2026 thay NĐ 175/2024;
  NĐ 212/2026 thay NĐ 111/2024 (phần điều kiện năng lực); NĐ 207/2026 thay NĐ 06/2021; TT 34/2026 thay TT 06/2021;
  TT 32/2026 thay TT 10/2021.
- Danh sách cũ của LuatVietnam "Toàn bộ VBPL lĩnh vực xây dựng hiện hành" (bài 22839, 12/11/2019)
  đã lỗi thời — **không dùng**.
- Danh sách này chỉ gồm VB có hiệu lực từ 01/7/2026, KHÔNG phải toàn bộ VB xây dựng còn hiệu lực
  (vd quy chuẩn QCVN, Luật Đất đai, PCCC không có ở đây).

"""
    DAU_TU_REF.mkdir(parents=True, exist_ok=True)
    ghi(DAU_TU_REF / "xay_dung_vbpl_luatvietnam_20260629.md", head + "\n".join(out) + "\n")

# ---------------------------------------------------------------------------------------------
# Tài chính DN nói chung (không phân biệt vốn NN): KHÔNG có danh mục nguồn → danh sách Agent đề xuất,
# toàn bộ phải xác minh trên TVPL trước khi dùng. Chỉ ghi số hiệu + chủ đề.
TAI_CHINH_DN = [
    ("Doanh nghiệp, quản trị", [
        ("59/2020/QH14", "Luật Doanh nghiệp 2020"),
        ("76/2025/QH15", "Luật sửa đổi, bổ sung Luật Doanh nghiệp (hiệu lực 01/07/2025 theo tin LuatVietnam)"),
        ("47/2021/NĐ-CP", "Nghị định hướng dẫn Luật Doanh nghiệp"),
        ("168/2025/NĐ-CP", "Nghị định về đăng ký doanh nghiệp"),
    ]),
    ("Vốn nhà nước tại DN (áp dụng khi có vốn NN — Vinatex/VGT là DN có vốn NN)", [
        ("68/2025/QH15", "Luật Quản lý và đầu tư vốn nhà nước tại doanh nghiệp"),
        ("91/2015/NĐ-CP", "Nghị định về đầu tư vốn NN vào DN và quản lý, sử dụng vốn, tài sản tại DN — TVPL: hết HL 01/01/2026; VB thay thế chưa tra"),
    ]),
    ("Chế độ tài chính trong DN", [
        ("45/2013/TT-BTC", "Thông tư hướng dẫn chế độ quản lý, sử dụng và trích khấu hao TSCĐ"),
        ("48/2019/TT-BTC", "Thông tư hướng dẫn trích lập và xử lý các khoản dự phòng"),
        ("16/2023/QH15", "Luật Giá 2023"),
        ("255/2026/NĐ-CP", "Nghị định quản lý thuế đối với giao dịch liên kết (xem thêm danh mục Thuế)"),
    ]),
    ("Huy động vốn, ngoại hối, thanh toán", [
        ("200/2026/NĐ-CP", "Nghị định về chào bán, giao dịch trái phiếu DN riêng lẻ tại thị trường trong nước (thay NĐ 153/2020)"),
        ("138/2026/TT-BTC", "Thông tư hướng dẫn NĐ 200/2026/NĐ-CP về trái phiếu DN riêng lẻ"),
        ("153/2020/NĐ-CP", "Nghị định cũ về trái phiếu DN riêng lẻ — KHÔNG dùng, giữ để tra lịch sử"),
        ("219/2013/NĐ-CP", "Nghị định về quản lý vay, trả nợ nước ngoài của DN không được Chính phủ bảo lãnh"),
        ("12/2022/TT-NHNN", "Thông tư hướng dẫn quản lý ngoại hối đối với vay, trả nợ nước ngoài của DN"),
        ("28/2005/PL-UBTVQH11", "Pháp lệnh Ngoại hối (sửa đổi bởi Pháp lệnh 06/2013/UBTVQH13)"),
        ("52/2024/NĐ-CP", "Nghị định về thanh toán không dùng tiền mặt"),
    ]),
]

def tai_chinh_dn():
    out = []; total = 0
    for nhom, ds in TAI_CHINH_DN:
        out.append(f"\n## {nhom}\n\n| Số hiệu | Chủ đề (Agent ghi, chưa phải tên chính thức) | Trạng thái (TVPL) |\n|---------|------|------|")
        for so, chu_de in ds:
            out.append(f"| {so} | {chu_de} | {trang_thai(so)} |"); total += 1
    head = f"""# Danh mục VBPL TÀI CHÍNH DOANH NGHIỆP (nói chung) — DANH SÁCH ĐỀ XUẤT, CHỜ XÁC MINH

**Nguồn:** KHÔNG có danh mục tổng hợp từ LuatVietnam/TVPL cho "tài chính DN nói chung" — đây là danh sách
**Agent đề xuất** ngày 28/10/2026 theo phạm vi User chốt ("Tài chính cho DN nói chung, không phân biệt có vốn
NN hay không"), ưu tiên VB liên quan trực tiếp DN dệt may. **Không dùng làm căn cứ** cho tới khi cột
Trạng thái có kết quả tra TVPL. Tên VB ở đây là mô tả chủ đề, không phải trích nguyên văn.

**Tổng: {total} văn bản đề xuất — đã tra TVPL đủ (28/10/2026).** Phát hiện khi tra: NĐ 153/2020 (trái phiếu DN
riêng lẻ) hết HL 05/06/2026 → bổ sung NĐ 200/2026 + TT 138/2026; NĐ 91/2015 hết HL 01/01/2026 (VB thay thế chưa tra).

{CACH_DUNG}
- Mảng Chứng khoán (Luật 54/2019/QH14, NĐ 155/2020/NĐ-CP, TT 96/2020/TT-BTC về CBTT…) và Đầu tư sẽ có danh
  mục riêng (đợt cập nhật tiếp theo) — không gộp vào đây.
"""
    ghi(HERE / "tai_chinh_dn_vbpl_de_xuat_20261028.md", head + "\n".join(out) + "\n")

if __name__ == "__main__":
    thue(); ke_toan(); xay_dung(); tai_chinh_dn()
