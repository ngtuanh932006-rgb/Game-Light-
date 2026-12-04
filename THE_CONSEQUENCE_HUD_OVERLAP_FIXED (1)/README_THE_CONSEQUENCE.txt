THE CONSEQUENCE - BẢN SỬA FONT VÀ HIỂN THỊ CHỮ

1. Giải nén toàn bộ ZIP, không chạy file bên trong ZIP.
2. Giữ nguyên thư mục the_consequence_assets cạnh file the_consequence.py.
3. Trên Windows, chạy Chay game.bat ở thư mục gốc. Launcher sẽ tìm Python có sẵn trên máy.
4. Nếu máy chưa có Python, cài Python 3 từ python.org và chọn "Add Python to PATH".
5. Nếu launcher báo thiếu Pygame, mở Command Prompt và chạy:
   py -m pip install pygame
6. Có thể chạy trực tiếp bằng lệnh:
   python the_consequence.py

SỬA LỖI CHỮ:
- Dùng Noto Sans làm font chính và DejaVu Sans làm font dự phòng.
- Chuẩn hóa Unicode NFC để dấu tiếng Việt không bị tách hoặc hiển thị sai.
- Tự xuống dòng, kể cả từ dài không có khoảng trắng.
- Tự giảm cỡ chữ khi câu thoại dài để hạn chế bị cắt.
- Font được đóng gói sẵn; không cần cài font vào Windows.

LƯU Ý:
- Không xóa thư mục the_consequence_assets/fonts.
- Nếu vẫn thấy chữ lỗi, hãy gửi ảnh chụp màn hình và tên màn hình/đoạn hội thoại.

HUD FIX: Story and choice HUD text is now rendered only once at native resolution. This removes doubled company title, duplicated stat counters, and overlapping keyboard hints.

CÀI ĐẶT:
- Mở SETTINGS trong menu chính để đổi tỷ lệ cửa sổ (2x, 3x, 4x), chế độ cửa sổ/toàn màn hình và tốc độ chữ.
- Có thể dùng chuột hoặc phím trái/phải để đổi tỷ lệ, lên/xuống để đổi tốc độ chữ, F để bật/tắt toàn màn hình; ESC để quay lại.
- Tùy chọn được lưu riêng theo người chơi tại %APPDATA%\TheConsequence\settings.json trên Windows.

ĐĂNG NHẬP / ĐĂNG KÝ:
- Khi mở game, đăng nhập hoặc tạo tài khoản mới trước khi vào menu chính.
- Tên tài khoản gồm 3-24 ký tự ASCII (a-z, 0-9, dấu gạch dưới); mật khẩu từ 8-128 ký tự.
- Dùng chuột hoặc phím TAB để chọn ô, ENTER để xác nhận; ESC hoặc nút THOÁT để thoát game.
- Tài khoản được lưu cục bộ tại %APPDATA%\TheConsequence\accounts.json. Mật khẩu lưu dưới dạng PBKDF2 hash có salt; đây là đăng nhập cục bộ, không đồng bộ qua mạng.

LƯU / TẢI GAME:
- Nhấn F5 trong hội thoại, màn hình lựa chọn hoặc khám phá để mở danh sách 6 ô lưu.
- Chọn ô trống rồi xác nhận để lưu; chọn ô đã có dữ liệu sẽ hỏi trước khi ghi đè.
- Chọn Hủy để quay lại danh sách ô lưu. Từ menu chính, chọn CONTINUE để chọn game đã lưu.
- Các ô lưu mới nằm tại %APPDATA%\TheConsequence\Saves. Save cũ cạnh file game được nhận làm ô lưu đầu tiên.
