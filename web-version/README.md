# THE CONSEQUENCE — Web

Phiên bản web dùng Flask và HTML/CSS. Kịch bản, các nhánh lựa chọn, chỉ số, ending và lời thoại khi khám phá văn phòng được lấy từ file Pygame đang chạy trong `Chay game.bat`; game desktop không bị sửa. Trong web, bạn có thể bấm vào tên đồng nghiệp để trò chuyện thay cho việc di chuyển nhân vật bằng bàn phím.

## Chạy trên Windows

Nhấp đúp `Chay web.bat`. Lần đầu cần có Internet để cài Flask. Trình duyệt sẽ mở tại `http://127.0.0.1:5000`.

Hoặc mở PowerShell tại thư mục này và chạy:

```powershell
..\.python312\python.exe -m pip install -r requirements.txt
..\.python312\python.exe app.py
```

Sau đó mở `http://127.0.0.1:5000`. Tiến trình web được lưu riêng trong `instance/saves/`, không ghi đè file save của game Pygame.

## Ghi chú

Bản web dùng cách bấm chọn nhân vật khi khám phá văn phòng, phù hợp với trình duyệt và màn hình cảm ứng.
