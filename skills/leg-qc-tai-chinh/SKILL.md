---
name: leg-qc-tai-chinh
description: "Soạn thảo Quy chế tài chính Tập đoàn Vinatex — quản lý vốn, đầu tư, lợi nhuận. Trigger: quy chế tài chính, quản lý vốn, phân phối lợi nhuận, đầu tư tài chính."
metadata:
  agents: ["LEG-DRAFT"]
  law_refs: ["Nghị định 10/2019/NĐ-CP", "Thông tư 36/2021/TT-BTC", "NQ 05/2023", "Luật DN 2020", "Thông tư 99/2025/TT-BTC (chế độ kế toán DN", "từ 01/01/2026)", "Thông tư 133/2016/TT-BTC sửa đổi TT 46/2025/TT-BTC"]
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
