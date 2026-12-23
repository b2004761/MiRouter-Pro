# Báo cáo V2.0 thử nghiệm

## Kết quả theo giai đoạn

| Giai đoạn | Đã kiểm tra | Giới hạn |
|---|---|---|
| 1. Nền | API GitHub trả success cho [Build 6](https://github.com/b2004761/MiRouter-Pro/actions/runs/51289372157). [Hồ sơ cũ](PADAVAN.md) ghi 7.549.185 byte. Đã kiểm tra CRC ảnh ICBM ngay tại máy. | Chưa tải và build lại độc lập artifact 6. Không coi Build 6 là ảnh phục hồi đã thử. |
| 2. WebUI | Chrome headless qua Playwright trên ASP nguồn đã ghép, mô phỏng NVRAM và HTTP. Sáu trang ở sáu viewport. Có thử màu, lưu lựa chọn, biểu đồ, điều hướng di động và độ rộng. | Chưa thử đủ menu, tab, mọi nút, Firefox, Safari hay thiết bị thật. [Báo cáo từ điển](translation.json) ghi 281/1870 khóa thay thế, 15,03%. Dòng HTML/JS do biểu thức chính quy gợi ý cần duyệt thủ công. |
| 3. Mạng | Hai trang WiFi, MiRouter, hai trang AP Client và WAN. Kiểm tra SSID, chế độ 4, action_mode qua FormData chặn tại submit. Thử preset Quad9, quy tắc hợp lệ và chuỗi sai. C validator biên dịch bằng GCC host. tc và iptables chạy mô phỏng. | Chưa thử POST tới httpd thật, kết nối vô tuyến, WISP, tự hoàn tác, chuyển mạng dự phòng, QoS dưới tải hay watchdog mới. |
| 4. Dịch vụ | Giữ cơ chế gốc theo cấu hình. | Chưa xác minh VPN, USB, bảo mật hay mức dùng tài nguyên. Xem [rào cản phát hành](SECURITY.md). |
| 5. Build | Ghép thành công ba cấu hình. 11 ca mkimage và verifier đạt với payload giả. Workflow thêm kiểm tra trình duyệt và báo cáo. | Dựng toolchain trong WSL dừng khi ổ C đầy. Ubuntu đã trở lại đọc ghi sau khi dọn bản sao tạm và khởi động lại WSL. Chưa biên dịch MIPS thành công, chưa có kích thước, SHA hay artifact V2. |
| 6. Thiết bị | Có [phiếu thử](HARDWARE.md) và [hướng dẫn hoàn tác](FLASH_LAYOUT.md). | Chưa flash hay thử cứu hộ. |

Các viewport theo CSS pixel gồm 360×800, 390×844, 412×915, 768×1024, 1366×768 và 1920×1080. Kết quả tại [nhật ký Chrome](chrome-test.txt). Thử nghiệm này dùng mock trong tests/dashboard.py, chưa dùng cây www giải nén từ TRX.

## Hồ sơ build

- LITE bỏ USB, filesystem USB, dịch vụ chia sẻ, IPSet và WireGuard. Giữ tc và QoS để không làm mất chức năng giới hạn IP.
- PRO giữ cấu hình trước với WireGuard, Samba 3.6, FTP, SFTP và các hệ thống tệp USB.
- ADVANCED bổ sung OpenVPN. Chưa triển khai plugin USB.
- [Workflow dự án](https://github.com/b2004761/MiRouter-Pro/actions/workflows/firmware.yml) có lựa chọn ALL, LITE, PRO hoặc ADVANCED sau khi đồng bộ commit. Build từ checkout sạch bằng bash tools/build.sh PRO khi đã có toolchain. Nên dùng runner Linux đủ chỗ trống, kiểm tra cả ổ vật lý chứa WSL.

Bước tiếp theo là chạy workflow từ mã mới, kiểm tra kết quả giải nén, ELF và module driver. Trước khi thử thiết bị phải hoàn tất xác thực lần đầu, kiểm tra bảo mật, xác minh cứu hộ và có ảnh hoàn tác phù hợp. Chưa có benchmark.
