---
name: leg-cbtt
description: "Công bố thông tin (CBTT) cho Vinatex — công ty đại chúng niêm yết HNX. Trigger: CBTT, công bố thông tin, báo cáo thường niên, sự kiện CBTT, giao dịch cổ phiếu nội bộ."
metadata:
  agents: ["LEG-CAPITAL", "LEG-COMPLY"]
  law_refs: ["Luật CK 2019 Điều 120-127", "Nghị định 155/2020/NĐ-CP", "Thông tư 96/2020/TT-BTC", "Quy chế HNX", "Thông tư 99/2025/TT-BTC"]
---

# leg-cbtt — Công bố Thông tin (CBTT)

## Mục đích
Đảm bảo Vinatex tuân thủ đầy đủ và đúng hạn nghĩa vụ CBTT theo pháp luật chứng khoán.

## Căn cứ pháp lý
- Luật CK 2019 Điều 120-127
- Nghị định 155/2020/NĐ-CP Điều 118-138
- Thông tư 96/2020/TT-BTC (hướng dẫn CBTT)
- Quy chế Quản trị Công ty theo Thông tư UBCKNN
- Quy chế niêm yết HNX

## CBTT Định kỳ

| Loại | Deadline | Nội dung bắt buộc | Ký bởi |
|------|----------|------------------|----|
| BCTC quý (chưa KT) | 45 ngày sau kỳ | Riêng + HN (nếu có) | TGĐ + KTT |
| BCTC bán niên (soát xét) | 45 ngày sau H1 | Riêng + HN | TGĐ + KTT + KTV |
| BCTC năm (đã KT) | 90 ngày sau năm | Riêng + HN + thuyết minh đầy đủ | TGĐ + KTT + KTV |
| Báo cáo thường niên | 110 ngày sau năm | 5 phần theo TT 96 | CTHĐQT + TGĐ |
| Báo cáo quản trị 6 tháng | 30 ngày sau H1 | Theo mẫu UBCKNN | TGĐ |
| Báo cáo quản trị năm | 30 ngày sau năm | Theo mẫu UBCKNN | TGĐ |

**Bộ BCTC CBTT từ kỳ 2026 (TT 99/2025 thay TT 200/2014):** B01-DN *Báo cáo tình hình tài chính* (tên mới, thay "Bảng cân đối kế toán") · B02-DN · B03-DN · B09-DN. Kiểm tra trước khi đăng:
- Tên mẫu và tiêu đề báo cáo đúng TT 99; thuyết minh nêu chế độ kế toán áp dụng và tác động chuyển đổi số liệu so sánh từ TT 200.
- Chỉ tiêu **Cổ tức, lợi nhuận phải trả (TK 332)** khớp NQ ĐHĐCĐ/HĐQT đã CBTT về chia cổ tức.
- Chi tiết lập/soát số liệu: skill `fin-lap-bctc-tt99`.

## CBTT Bất thường — Sự kiện & Deadline

**Trong 24 giờ kể từ khi xảy ra:**

| Sự kiện | Nội dung CBTT |
|---------|--------------|
| Quyết định HĐQT quan trọng | Tóm tắt NQ + đính kèm bản đầy đủ |
| Thay đổi thành viên HĐQT/BKS/TGĐ | Thông tin người vào/ra + lý do |
| ĐHĐCĐ bất thường | Triệu tập + kết quả |
| Giao dịch lớn (> 15% VĐL) | Loại giao dịch, giá trị, đối tác |
| Vay nợ lớn (> 30% VĐL) | Điều kiện vay, kỳ hạn, lãi suất |
| Khởi kiện/bị kiện trọng yếu | Tóm tắt nội dung, giá trị |
| Thay đổi kiểm toán viên | Lý do thay đổi, KTV mới |
| Phá sản, giải thể | Quyết định của cơ quan có thẩm quyền |

**Trong 3 ngày làm việc:**
- Ký kết HĐ quan trọng (> 15% tổng tài sản)
- Kết quả phát hành chứng khoán

## Giao dịch Cổ phiếu Nội bộ

**Danh sách người nội bộ bắt buộc:**
- Thành viên HĐQT (kể cả thành viên độc lập)
- Thành viên BKS
- TGĐ, P.TGĐ, KTT
- Và người liên quan (vợ/chồng, con chưa thành niên, con nuôi)

**Quy trình giao dịch:**

```
Người nội bộ muốn giao dịch
        │
        ▼
Đăng ký giao dịch bằng văn bản gửi HNX + VGT
(TỐI THIỂU 3 NGÀY LÀM VIỆC TRƯỚC)
        │
        ▼
Thực hiện giao dịch
(Phải hoàn thành trong thời gian đăng ký)
        │
        ▼
Báo cáo kết quả giao dịch → HNX + VGT
(TRONG VÒNG 3 NGÀY LÀM VIỆC SAU)
```

**Cấm giao dịch:**
- Trong vòng 30 ngày trước ngày công bố BCTC năm/quý (insider trading)
- Trong thời gian đang có thông tin nhạy cảm chưa công bố
- Trong thời gian HĐQT đang xem xét giao dịch trọng yếu

## Kênh CBTT

| Kênh | Bắt buộc | Ghi chú |
|------|---------|---------|
| Hệ thống CBTT HNX | ✅ | Kênh chính thức |
| Website VGT (vgt.vn) | ✅ | Đăng đồng thời với HNX |
| UBCKNN (ssc.gov.vn) | Trường hợp đặc biệt | Khi UBCK yêu cầu |

## Xử phạt vi phạm CBTT (Nghị định 156/2020/NĐ-CP)

| Vi phạm | Mức phạt |
|---------|---------|
| CBTT chậm | 100-150 triệu VND |
| CBTT sai/thiếu nội dung bắt buộc | 150-200 triệu VND |
| Không CBTT giao dịch cổ phiếu nội bộ | 100-150 triệu VND |
| Insider trading | 200-500 triệu + hình sự (nếu cấu thành tội phạm) |

## Checklist CBTT hàng quý cho Ban Pháp chế

- [ ] BCTC quý đã nộp đúng hạn (45 ngày)
- [ ] Không có sự kiện bất thường nào bị bỏ sót trong kỳ
- [ ] Danh sách người nội bộ đã cập nhật
- [ ] Giao dịch cổ phiếu nội bộ (nếu có) đã báo cáo đúng quy trình
- [ ] Thông báo mời họp ĐHĐCĐ (nếu có) đã CBTT đúng hạn
