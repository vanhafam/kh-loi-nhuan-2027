# Quy tắc làm việc với repo này

## Nguyên tắc lưu skill 2 nơi (bắt buộc — yêu cầu của người dùng)

Quy tắc người dùng (chốt 09/10/2026): **"1 skill = 1 bản, lưu 2 nơi: máy + OneDrive"**; nếu 2 bản khác nhau → chọn bản đầy đủ hơn.

1. **Máy tính (bản gốc Claude Code dùng):** `%USERPROFILE%\.claude\skills\<tên-skill>\`
2. **OneDrive (bản sao lưu):** `D:\ONEDRIVE_...\OneDrive - VINATEX\...\AI Agent\Skill set\Claude Code - Sao luu\skills\`
   — tự đồng bộ bằng hook `Stop` trên máy (script `backup_claude_sharepoint.py`) sau mỗi lượt; chỉ cần đưa skill về nơi 1.

Bản trên claude.ai: giữ nhưng cập nhật (gói bằng `dong_goi_skill_claude_ai.py` trên máy, hoặc file `.skill` → Save skill).

Cách làm từ phiên cloud:
- Phiên cloud **không** truy cập được ổ C/D. Phải hoàn tất trong phiên chạy trên máy (Terminal / Claude Desktop), lấy file từ nhánh GitHub của phiên cloud.
- **Không ghi đè mù** skill trên máy: bản trên máy có thể mới hơn bản claude.ai (vd leg-* đã nâng cấp trên máy). Phải gộp (merge) phần thay đổi.
- Chưa hoàn tất trên máy → báo rõ "chưa lưu vào máy + OneDrive".

Lưu ý:
- Bản skill trong `/root/.claude/skills/synced/` chỉ là **bản sao chỉ đọc**; sửa ở đó không lưu lên tài khoản.
- Frontmatter chỉ dùng các khóa `name`, `description`, `license`, `allowed-tools`, `metadata`, `compatibility`. Đặt `description` trong ngoặc kép nếu có dấu `:`. Các trường riêng như `agents`, `law_refs` phải nằm dưới `metadata`.
- Kiểm tra sau khi người dùng Save: đọc `manifest.json` trong thư mục synced, xem `updatedAt` mới và mỗi skill chỉ có 1 bản.
- Chưa có xác nhận Save thì phải báo cho người dùng: "chưa lưu lên claude.ai".
