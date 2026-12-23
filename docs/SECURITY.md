# An toàn trước phát hành

**Chưa đủ điều kiện phát hành.** Phần đăng nhập kế thừa mặc định Padavan. Chưa có quy trình bắt buộc tạo mật khẩu riêng lần đầu. Chỉ thử qua LAN cách ly khi đã có ảnh đạt kiểm tra. Đổi mật khẩu trước khi kết nối WAN. Cần kiểm tra từ phía WAN rằng không truy cập được HTTP, HTTPS, SSH hoặc Telnet, kể cả qua IPv6 và cấu hình cũ.

- Overlay tắt Telnet, UPnP, Samba và cả hai radio trong mặc định. Cờ build HTTPS không chứng minh chứng chỉ hay phiên đăng nhập an toàn.
- Quy tắc QoS được kiểm tra cả ở form, hai đường ghi httpd và script thiết bị. Tối đa 32 bộ IPv4, kbit/s tải xuống, kbit/s tải lên. Script từ chối khi Hardware NAT đang bật. Khi xóa quy tắc, chỉ dọn hàng đợi có handle 71: do script đánh dấu. Không dùng đồng thời với trình QoS khác.
- SSID của danh sách quét mới hiển thị qua textContent và tên ở danh sách gốc được escape. Không lưu khóa WiFi trong localStorage. Cần kiểm tra riêng dữ liệu quét ở endpoint JavaScript gốc và mã hóa đầu ra theo ngữ cảnh trên các trang khác.
- Chưa kiểm chứng đầy đủ chống CSRF, giới hạn đăng nhập sai, timeout phiên, chính sách USB, phiên bản thư viện, cấu hình SSH và firewall. Không bật truy cập quản trị từ xa. Không xem CRC32 hay SHA-256 tự tạo là chữ ký xác thực nguồn.
- Workflow chỉ cấp quyền đọc mã và tải thư mục out sau khi test. Không tạo Release. Không đặt bản sao lưu, tệp cấu hình cá nhân hoặc bí mật vào thư mục xuất.
