# Quy tắc làm việc với repo này

## Nguyên tắc lưu skill 2 nơi (bắt buộc)

Mỗi khi tạo mới hoặc cập nhật skill, luôn lưu ở **cả 2 nơi**:

1. **GitHub (bản nguồn, có lịch sử):**
   - Thư mục nguồn: `skills/<tên-skill>/SKILL.md` (+ `references/` nếu có)
   - Gói cài đặt: `skills-dist/<tên-skill>.skill`
   - Cập nhật bảng thay đổi trong `skills/README.md`, rồi commit và push.

2. **claude.ai Skills (bản đang chạy):**
   - Đóng gói bằng `package_skill.py` của skill-creator thành file `.skill`
   - Gửi file `.skill` cho người dùng (SendUserFile) để họ bấm **Save skill**
   - Giữ nguyên tên skill cũ (không thêm -v2), để ghi đè đúng bản đang dùng.

Lưu ý:
- Bản skill trong `/root/.claude/skills/synced/` chỉ là **bản sao chỉ đọc**; sửa ở đó không lưu lên tài khoản.
- Frontmatter chỉ dùng các khóa `name`, `description`, `license`, `allowed-tools`, `metadata`, `compatibility`. Đặt `description` trong ngoặc kép nếu có dấu `:`. Các trường riêng như `agents`, `law_refs` phải nằm dưới `metadata`.
- Kiểm tra sau khi người dùng Save: đọc `manifest.json` trong thư mục synced, xem `updatedAt` mới và mỗi skill chỉ có 1 bản.
- Chưa có xác nhận Save thì phải báo cho người dùng: "chưa lưu lên claude.ai".
