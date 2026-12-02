---
name: leg-qc-tai-chinh
description: "Soạn thảo Quy chế tài chính Tập đoàn Vinatex — quản lý vốn, đầu tư, lợi nhuận. Trigger: quy chế tài chính, quản lý vốn, phân phối lợi nhuận, đầu tư tài chính."
agents:
- LEG-DRAFT
law_refs:
- Nghị định 10/2019/NĐ-CP
- Thông tư 36/2021/TT-BTC
- NQ 05/2023
- Luật DN 2020 (sửa đổi bởi Luật 76/2025/QH15)
- Luật Quản lý thuế 2025 (hiệu lực 01/07/2026)
- Luật Thuế TNCN 2025 (hiệu lực 01/07/2026)
- NĐ 252/253/254/2026/NĐ-CP hướng dẫn thuế (hiệu lực 01/07/2026)
- NĐ 255/2026/NĐ-CP quản lý thuế giao dịch liên kết (hiệu lực 01/07/2026)
- TT 87/2026/TT-BTC (giảm trừ gia cảnh
- hiệu lực 01/07/2026)
- Luật 68/2025/QH15
- Thông tư 99/2025/TT-BTC (chế độ kế toán DN từ 01/01/2026)
- Thông tư 133/2016/TT-BTC sửa đổi bởi TT 46/2025/TT-BTC
---

# leg-qc-tai-chinh — Quy chế Tài chính Tập đoàn

## Nội dung bắt buộc

### Chương 1: Quản lý vốn đầu tư tại DN thành viên
- Sổ theo dõi vốn từng DN (giá gốc + giá trị hợp lý), đánh giá hiệu quả định kỳ (ROE/ROA)
- Điều kiện và thẩm quyền điều chuyển vốn giữa DN thành viên (theo ngưỡng NQ 05/2023)

### Chương 2: Phân phối Lợi nhuận sau Thuế
Thứ tự trích lập:
1. Quỹ phát triển SX-KD (≥30%)
2. Quỹ khen thưởng, phúc lợi (tối đa theo quy định)
3. Quỹ dự phòng tài chính (nếu chưa đủ 10% VĐL)
4. Cổ tức (phần còn lại, theo NQ ĐHĐCĐ)

Điều kiện chi cổ tức: BCTC đã KT có lợi nhuận · hoàn thành nghĩa vụ thuế · không vi phạm tỷ lệ an toàn TC.

**Hạch toán bắt buộc ghi trong quy chế (theo chế độ kế toán đơn vị áp dụng):**

| Nghiệp vụ | TT 99/2025 (DN thông thường) | TT 133 (DNNVV) | Hồ sơ lưu |
|---|---|---|---|
| Trích quỹ từ LNST | N 421 · C 414 / 418 / 353 | N 421 · C 418 / 353 (không có 414) | NQ; quy chế; bảng phân phối LN |
| Công bố chia cổ tức/LN bằng tiền | N 421 · C **332** | N 421 · C 3388 | NQ phân phối; danh sách nhận |
| Khấu trừ thuế TNCN (cổ đông cá nhân) | N 332 · C 3335 | N 3388 · C 3335 | Bảng tính thuế; chứng từ khấu trừ |
| Chi trả | N 332 · C 111/112 | N 3388 · C 111/112 | Chứng từ chi; giấy nộp thuế |

> Quy chế nên quy định: (i) chế độ kế toán áp dụng cho từng DN thành viên; (ii) chi cổ tức/góp vốn vào DN khác **không dùng tiền mặt**; (iii) số dư 332/3388 cuối kỳ phải khớp NQ đã công bố trừ số đã trả. Chi tiết định khoản: `fin-lap-bctc-tt99` (references/so-tay-dinh-khoan-2026.md).

### Chương 3: Đầu tư Tài chính và Cho vay
- Đầu tư TC: phù hợp ngành cốt lõi · ngưỡng phê duyệt per NQ 05/2023 · hồ sơ gồm phân tích khả thi + thẩm định rủi ro + kế hoạch thoái vốn
- Cho vay nội bộ: lãi suất ≥ lãi suất huy động BQ ngân hàng · HĐ chuẩn · theo dõi thu hồi nợ

### Chương 4: Kiểm soát Giao dịch Bên Liên Quan
Danh mục bên liên quan: TV HĐQT/BKS/TGĐ + người liên quan · cổ đông >5% · DN thành viên.
Nguyên tắc arm's length: giá giao dịch nội bộ phản ánh giá thị trường.

| Giá trị GD | Thẩm quyền |
|-----------|-----------|
| Nhỏ | TGĐ phê duyệt, báo cáo HĐQT |
| Trung bình | HĐQT phê duyệt |
| > 35% tổng TS | ĐHĐCĐ phê duyệt |

### Chương 5: Ngưỡng Phân cấp (từ NQ 05/2023)
Điền ngưỡng cụ thể khi soạn thảo — TGĐ / HĐQT / ĐHĐCĐ theo từng loại giao dịch: NVL · TSCĐ · vay NH · đầu tư vào DN khác.

### Chương 6: Báo cáo TC DN Thành viên → Tập đoàn

| Loại | Tần suất | Deadline |
|------|---------|---------|
| Báo cáo KQKD | Tháng | Ngày 15 tháng sau |
| BCTC quý | Quý | 15 ngày sau kỳ |
| BCTC năm sơ bộ | Năm | 31/01 năm sau |
| BCTC kiểm toán | Năm | 31/03 năm sau |

**Mẫu biểu BCTC theo chế độ kế toán (áp dụng từ kỳ 2026):**

| Báo cáo | TT 99/2025 | TT 133 sửa đổi TT 46/2025 |
|---|---|---|
| Tình hình tài chính | B01-DN "Báo cáo tình hình tài chính" | B01a-DNN / B01b-DNN |
| Kết quả HĐKD | B02-DN | B02-DNN |
| Lưu chuyển tiền tệ | B03-DN | B03-DNN (khuyến khích) |
| Thuyết minh | B09-DN | B09-DNN |
| Bảng cân đối tài khoản | Không áp dụng F01-DNN | F01-DNN gửi kèm cho cơ quan thuế |

Quy chế yêu cầu DN thành viên: khóa sổ trước khi lập BCTC (TK DT, CP đã kết chuyển; TK 911 không còn số dư); đối chiếu công nợ 131/331 theo đối tượng; loại trừ giao dịch nội bộ (136/336, DT nội bộ) khi tổng hợp. Quy trình lập: skill `fin-lap-bctc-tt99`.

## Cập nhật VBPL (rà soát 2026-08-13 qua leg-search-vbpl)
Từ 01/07/2026 hiệu lực đồng thời **Luật Quản lý thuế 2025** và **Luật Thuế TNCN 2025** cùng loạt nghị định hướng dẫn (NĐ 252, 253, 254/2026/NĐ-CP). Quan trọng nhất cho Chương 4 (Kiểm soát Giao dịch Bên Liên Quan) của skill này:
- **NĐ 255/2026/NĐ-CP** (hiệu lực 01/07/2026) — quản lý thuế đối với giao dịch liên kết của DN có quan hệ liên kết. Đây là văn bản trực tiếp áp dụng cho giao dịch nội bộ Vinatex ↔ DN thành viên, cần tích hợp vào nguyên tắc arm's length và hồ sơ xác định giá giao dịch liên kết của Chương 4.
- Luật Quản lý thuế 2025: giảm thời hạn khai bổ sung hồ sơ khai thuế từ 10 năm xuống 5 năm.
Chưa đối chiếu nội dung chi tiết NĐ 255/2026 với Chương 4 — cần chạy `leg-search-vbpl` lấy toàn văn trước khi áp dụng cho case cụ thể.

## Danh mục VBPL hiện hành đã nạp (28/10/2026 — `references/`)
| Lĩnh vực | File | Nguồn | Ghi chú |
|---|---|---|---|
| Thuế | `references/thue_vbpl_luatvietnam_20261012.md` | LuatVietnam xlsx tới 12/10/2026 (301 VB) | 38 VB trọng yếu chọn tay (TNDN, GTGT, TNCN, QLT, hóa đơn, xử phạt, GDLK, thuế XNK) — đã tra TVPL 28/10/2026 |
| Kế toán | `references/ke_toan_vbpl_luatvietnam_20261006.md` | LuatVietnam bài 06/10/2026 (Luật KT 88/2015 + 29 VB) | Chế độ kế toán DN = TT 99/2025/TT-BTC từ 01/01/2026; TT 118/2026 (IFRS) HL 01/01/2027 |
| Tài chính DN (chung) | `references/tai_chinh_dn_vbpl_de_xuat_20261028.md` | KHÔNG có danh mục nguồn — Agent đề xuất | 17 VB, đã tra đủ: NĐ 91/2015 hết HL 01/01/2026; NĐ 153/2020 (trái phiếu DN riêng lẻ) hết HL 05/06/2026 → NĐ 200/2026 + TT 138/2026; TT 12/2022/TT-NHNN sửa bởi TT 80/2025 |
| Xây dựng | `../leg-qc-dau-tu/references/xay_dung_vbpl_luatvietnam_20260629.md` | LuatVietnam, 25 VB hiệu lực từ 01/7/2026 | 13 VB trọng yếu đã tra TVPL: đều còn hiệu lực |

- Cột "Trạng thái (TVPL)" = kết quả tra thuvienphapluat.vn (tài khoản trả phí); "chưa xác minh" = chưa tra.
  Khai kết quả tra mới vào dict `XAC_MINH` của `references/build_vbpl_ref.py` rồi chạy `python -I build_vbpl_ref.py`
  (sinh lại cả 4 file). File nguồn lưu ở `references/_nguon/`.
- TVPL chặn tra cứu tốc độ cao (hiện "mã bảo vệ"): tra từng VB cách nhau vài giây; gặp mã bảo vệ → User tự nhập, Agent không nhập.


## Quy chế Tài chính nội bộ Vinatex (cập nhật B8 — 11/11/2026)
- **Hiện hành: QĐ 387/QĐ-TĐDMVN 30/12/2017** (HL 01/01/2018; 3 chương 24 điều): Đ2 chi phối = > 50% VĐL; Đ5.3 vay: HĐQT ≥ 35% tổng tài sản; Đ5.4 bảo lãnh chỉ cho DN vốn chi phối, TGĐ ≤ 35% vốn đầu tư tại DN, tối đa 50 tỷ/DN; Đ6.3 đầu tư ra ngoài: TGĐ < 10 tỷ; Đ6.5 chuyển nhượng dưới giá sổ sách → trình HĐQT; Đ20.2a quỹ khen thưởng thưởng đột xuất NĐD; Đ24 NĐD dùng quy chế để xây dựng quy chế tài chính tại DN. Ngưỡng TGĐ đã bị NQ 05/QCHĐ HĐQT nâng lên 100 tỷ.
- **Dự thảo V10 (04/8/2026) (dự thảo, chưa ban hành):** 25 điều, thay QĐ 387 phần Tài chính; Đ6 cho vay/bảo lãnh chỉ công ty con, có biện pháp bảo đảm, TGĐ < 100 tỷ; Đ7.3 góp vốn TGĐ < 100 tỷ (ROE ≥ 10%); Đ7.4 thực hiện quyền cổ đông qua NĐD theo "Quy định về chế độ hoạt động của NĐD"; Đ7.5 chuyển nhượng vốn công khai, cạnh tranh; Đ20.3c trích thưởng ban QLĐH và NĐD từ LNST.
- QĐ 3780/QĐ-BTC 2007 (QC QLTC công ty mẹ–con thời DNNN): hết hiệu lực.

## Dự thảo V2 QC quản lý, sử dụng ngân sách cho Nhiệm vụ KHCN, ĐMST và CĐS (ghi nhận 26/11/2026 — dự thảo, chưa ban hành)
- Chi tiết 20 điều: `references/qc_ngan_sach_khcn_du_thao_v2.md`. Dự kiến QĐ HĐQT tháng 12/2026; 5 chương 20 điều.
- Cốt lõi: 4 nhóm nguồn (chi phí hằng năm · Quỹ phát triển KH&CN tối đa 20% thu nhập tính thuế, phải dùng ≥ 70% trong 05 năm · tài trợ/hiến tặng · nguồn khác), không bù trừ giữa nguồn, quyết toán riêng từng nguồn; thẩm quyền HĐQT ≥ 100 tỷ / TGĐ < 100 tỷ, cấm chia nhỏ; Ban ĐTPT đầu mối, Ban TCKT thẩm định + quyết toán; Đ9 thù lao TV HĐQT tham gia nhiệm vụ ngoài tổng mức ĐHĐCĐ; Đ12 kết quả thuộc sở hữu Tập đoàn.
- Xét chọn/nghiệm thu nhiệm vụ KHÔNG thuộc Quy chế này → Quy chế tổ chức và hoạt động HĐ Khoa học và Đào tạo.

## Cập nhật VBPL (rà soát 2026-11-23 — chỉ VB liên quan công việc Vinatex)

- **NQ 43/2026/QH16** (HL 24/08/2026, áp dụng kỳ tính thuế 2026 và 2027) + **NĐ 398/2026/NĐ-CP** hướng dẫn (BH 29/10/2026, HL 29/10/2026): giảm 30% thuế TNDN phải nộp cho DN/tổ chức có doanh thu năm ≤ 10 tỷ đồng (trừ DN hình thành do chia, tách sau 24/08/2026 mà tổng doanh thu sau chia tách > 10 tỷ); DN đang hưởng ưu đãi → giảm 30% trên số thuế sau ưu đãi. Phần lớn ĐVTV Vinatex doanh thu > 10 tỷ → thường KHÔNG áp dụng; chỉ kiểm tra khi DN nhỏ. Nguồn: vanban.chinhphu.vn + TVPL (còn HL).
- Đã thông qua, chờ số hiệu: Luật sửa đổi Luật Kế toán + Luật Kiểm toán độc lập — 21/11/2026, HL dự kiến 01/03/2027 (người ký BCTC cho khách hàng khi làm dịch vụ kế toán phải có chứng nhận năng lực); Luật sửa đổi Luật Thuế TNDN, Thuế SDĐ phi NN, Thuế TNCN — 20/11/2026.
- TVPL 20/10–23/11/2026: không có Thông tư mới lĩnh vực Kế toán–Kiểm toán; TT mới lĩnh vực Thuế–Phí chỉ là phí/lệ phí chuyên ngành (không liên quan).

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
