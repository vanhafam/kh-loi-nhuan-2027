# Quy tắc làm việc với repo này

## Nguyên tắc lưu skill 2 nơi (bắt buộc — yêu cầu của người dùng)

Mỗi khi tạo mới hoặc cập nhật skill, **luôn lưu file skill vào cả 2 nơi trên máy tính của người dùng**:

1. **Ổ D** — đường dẫn: `D:\<CHƯA XÁC NHẬN — hỏi người dùng>`
2. **OneDrive** — đường dẫn: `<CHƯA XÁC NHẬN — hỏi người dùng>`

Cách làm:
- Phiên cloud không truy cập được ổ D/OneDrive. Phải kết nối máy người dùng (Remote Control: `list_computer_folders` → `request_computer_folder`), hoặc làm việc trong phiên chạy trên máy (Claude Desktop / `claude remote-control`).
- Không kết nối được → gửi file `.skill` + thư mục skill cho người dùng, **nói rõ "chưa lưu vào ổ D và OneDrive"**, không báo là đã xong.
- Ngoài 2 nơi trên, vẫn: cài lên claude.ai bằng file `.skill` (Save skill) và giữ bản trong repo `skills/`, `skills-dist/`.

Lưu ý:
- Bản skill trong `/root/.claude/skills/synced/` chỉ là **bản sao chỉ đọc**; sửa ở đó không lưu lên tài khoản.
- Frontmatter chỉ dùng các khóa `name`, `description`, `license`, `allowed-tools`, `metadata`, `compatibility`. Đặt `description` trong ngoặc kép nếu có dấu `:`. Các trường riêng như `agents`, `law_refs` phải nằm dưới `metadata`.
- Kiểm tra sau khi người dùng Save: đọc `manifest.json` trong thư mục synced, xem `updatedAt` mới và mỗi skill chỉ có 1 bản.
- Chưa có xác nhận Save thì phải báo cho người dùng: "chưa lưu lên claude.ai".
