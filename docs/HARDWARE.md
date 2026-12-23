# Phần cứng MI-MINI

Phạm vi duy nhất là Xiaomi Mi WiFi Mini R1CM, MT7620, MIPS 24KEc, RAM 128 MiB và SPI Flash 16 MiB theo hồ sơ thiết bị. Ethernet 100 Mbps, USB 2.0. Hai dòng driver theo cấu hình nguồn là 2.7 cho RT2860V2 và 3.0 cho MT76X2. Giữ kernel 3.4 của nền và cấu hình hãng. Không thay EEPROM, MAC, xung CPU, vùng quản lý tần số hoặc giới hạn công suất.

## Phiếu thử thiết bị

1. Đọc nhãn, mã board, /proc/mtd và thông tin boot. Xác minh có thể vào cứu hộ và rời đi mà không ghi flash. Dừng nếu chưa xác nhận. Dấu Breed 1.1 r1280 hay U-Boot không đủ để kết luận.
2. Giữ bản sao gốc ngoại tuyến như hướng dẫn [bố cục flash](FLASH_LAYOUT.md). Chỉ thử khi có ảnh hoàn tác đã kiểm chứng. Cắm một máy LAN, ngắt WAN, bảo đảm cấp điện ổn định.
3. Sau khi có bản đã qua kiểm tra build, kiểm tra khởi động nguội, cấp DHCP, địa chỉ quản trị, đổi mật khẩu, MAC từng radio và vùng phát. Ghi nhật ký nối tiếp nếu có. Không ghi thông tin xác thực.
4. Thử từng chiều 2,4 ↔ 5 GHz, cả cùng băng, cầu LAN và WISP. Kiểm tra DHCP duy nhất, địa chỉ WAN, gateway, DNS, Internet và khi tắt rồi bật lại AP nguồn. Kiểm tra mất điện trong vận hành bình thường.
5. Đo thông lượng LAN/WAN và độ trễ khi tải hai chiều với NAT nhanh, rồi với QoS. Kiểm tra CPU, RAM, số lần mất liên kết, nhiệt độ nếu có cảm biến. Thử USB, tháo an toàn, Samba và VPN riêng theo profile. Lưu kết quả theo SHA-256 ảnh.

Chưa có phép đo phần cứng V2.0. Không suy ra mức tăng tốc từ phiên bản driver.
