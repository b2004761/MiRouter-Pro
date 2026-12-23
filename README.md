# MiRouter Pro 2027 · MI-MINI

Bản thử nghiệm trên Padavan 20210203. Không ép xung. Không hỗ trợ WireGuard. Các ghi chú V2.0 bên dưới là lịch sử. Chưa thử phần cứng hoặc phục hồi bằng Breed.

Từ điển và nhãn tĩnh có sử dụng bản dịch máy ngoại tuyến đã chỉnh sửa từ Argos English–Vietnamese, mô hình OPUS-MT của Jörg Tiedemann và Santhosh Thottingal ([nguồn](https://github.com/Helsinki-NLP/OPUS-MT-train), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Kiểm tra khóa từ điển không thay thế kiểm duyệt ngôn ngữ từng trang.

# MiRouter Pro V2.0 · MI-MINI · Padavan 20210203

Nhánh thử nghiệm riêng dựa trên [pexcn/padavan](https://github.com/pexcn/padavan/tree/7ad1b9c5ae6cb75f90dbfe0c8befdfee5993fe8f). Dùng workflow legacy.yml. Cấu hình mới dùng tiếng Việt qua EN.dict, LAN 192.168.2.1 và tắt hai radio khi khởi tạo. Cấu hình đã lưu có thể khác. Thiết lập lần đầu qua LAN cách ly, đổi mật khẩu và đặt khóa WiFi trước khi bật mạng. Chưa có thử nghiệm phần cứng hoặc xác minh truy cập cứu hộ.

Giữ Storage 256 KiB và bỏ PLL600 của template. LITE có QoS, PRO bổ sung USB, Samba, FTP, SFTP. ADVANCED thêm OpenVPN. Nền này không có WireGuard. Không dùng ảnh khác model. Xem hướng dẫn [sao lưu và phục hồi](docs/FLASH_LAYOUT.md).

Phần dưới và báo cáo V2 cũ mô tả nhánh Padavan-NG, không áp dụng cho kết quả build 20210203.

---

# MiRouter Pro V2.0 · Xiaomi MI-MINI

**Design by Trường**

[Báo cáo V2.0](docs/COMPATIBILITY.md) · [Kiến trúc](docs/ARCHITECTURE.md) · [So sánh nguồn](docs/PADAVAN_ANALYSIS.md) · [Tham khảo RT-AC1200](docs/RT_AC1200.md)

Chưa có ảnh V2.0 được xác minh. Ảnh chụp bên dưới từ phiên bản trước. Workflow mới cần được đồng bộ lên GitHub trước khi chạy.

[![Firmware](https://github.com/b2004761/MiRouter-Pro/actions/workflows/firmware.yml/badge.svg)](https://github.com/b2004761/MiRouter-Pro/actions/workflows/firmware.yml)

Bản thử nghiệm cho Xiaomi Mi WiFi Mini, MT7620, RAM 128 MiB, Flash 16 MiB. Chưa xác nhận khởi động trên thiết bị thật. Không dùng cho Mi Nano, Mi 3, Mi 4A hoặc bản có sơ đồ flash khác.

![Cài đặt WiFi theo phong cách Padavan, dùng dữ liệu mô phỏng](docs/preview.jpg)

Ảnh minh họa dùng số liệu mẫu. Thanh trạng thái gốc của Padavan hiển thị CPU, RAM, thời gian chạy và hai băng tần. Mở WiFi 2.4 GHz hoặc 5 GHz từ danh mục. Biểu mẫu gửi thiết lập qua cơ chế gốc của Padavan. Trên điện thoại, nhấn Danh mục quản trị để mở menu.

[Xem bản điện thoại](docs/mobile.jpg) · [Tùy chọn màu](docs/colors.jpg)

## Biên dịch

1. Vào [Actions → MiRouter Pro V2.0](https://github.com/b2004761/MiRouter-Pro/actions/workflows/firmware.yml). Chọn **Run workflow → main → Run workflow** nếu cần chạy thủ công. Mỗi push thay đổi src, tools, tests hoặc workflow trên main đều tự kích hoạt.
2. Lượt đầu dựng trình biên dịch MIPS. Các lần sau dùng lại cache nếu còn hiệu lực. Khi đang có một lượt chạy, bản mới nhất chờ lượt đó hoàn tất. GitHub có thể thay thế lượt đang chờ bằng lượt mới hơn.
3. Mở lượt có dấu tích xanh và có bước **Build and check MI-MINI**. Tải **Artifacts → MiRouter-Pro-V2.0-MI-MINI-PRO-…** trong vòng 14 ngày. Không có bước tự nạp, không cần khai báo token hay mật khẩu router.
4. Giải nén và kiểm tra SHA-256 với lệnh PowerShell bên dưới. Đối chiếu kết quả với SHA256SUMS và report.json. Nếu không khớp, không dùng file.

~~~powershell
Get-FileHash .\MiRouter-Pro-V2.0-MI-MINI-PRO.trx -Algorithm SHA256
Get-Content .\SHA256SUMS
~~~

Kho chứa phần tùy chỉnh và công cụ tái tạo. Actions lấy [Padavan-NG tại commit cố định](https://github.com/nilabsent/padavan-ng/tree/a1004d9be44d1b663ba3116f5ca52120b2f40300), áp dụng profile trong configs và tools/prepare.py, biên dịch rồi kiểm tra ảnh. Công cụ và thư viện phụ thuộc vẫn cần kết nối mạng. Các thành phần Padavan, Linux và driver giữ giấy phép riêng của tác giả. Cần kiểm tra quyền phân phối và nghĩa vụ cung cấp mã nguồn tương ứng trước khi phát hành rộng rãi.

## Phạm vi và cách dùng

- Khi dùng cấu hình mặc định mới, kết nối qua dây LAN, tách WAN và không nối thiết bị khác. Địa chỉ quản trị là 192.168.2.1, tài khoản mặc định của Padavan là admin/admin. Đổi mật khẩu quản trị ngay. Đặt mã vùng phù hợp, bảo mật WPA2-AES và khóa WiFi riêng trước khi bật từng băng tần. WiFi, Telnet, UPnP và chia sẻ Samba mặc định tắt. Cấu hình cũ còn lưu có thể thay đổi các giá trị này.
- Chọn **Giao diện và tiện ích** ở menu trái hoặc mở [MiRouter.asp](http://192.168.2.1/MiRouter.asp). Dùng **Giao diện và cá nhân hóa** để chọn một trong tám màu, dùng bộ chọn màu, nhập #RRGGBB hoặc khôi phục mặc định. Có Classic, sáng, tối, AMOLED và theo hệ thống. Màu nhấn cũng áp dụng cho các trang Padavan dùng thanh điều hướng chung. Tùy chọn lưu theo trình duyệt và địa chỉ web.
- Phần tiện ích và 281 khóa từ điển giao diện có tiếng Việt. Một số trang chuyên sâu và trợ giúp của Padavan còn tiếng Anh.
- Chọn Router hoặc AP trong Chế độ hoạt động. Dùng Cầu nối/AP Client trên băng tần mong muốn để thu sóng. WISP phụ thuộc chế độ AP Client và lựa chọn WAN. Thiết lập giờ phát sóng trong WiFi của từng băng tần. Tránh tạo vòng lặp khi đang nối dây LAN.
- Để tự kết nối lại, chọn giám sát Internet liên tục, khai báo máy chủ kiểm tra phù hợp và chọn Kết nối lại WAN khi mất mạng. Theo dõi lưu lượng thực tế và thiết bị ở Bản đồ mạng. Có lọc MAC, USB, SMB, FTP, SSH và WireGuard qua các mục gốc. Các dịch vụ cần cấu hình riêng. Không mở quản trị từ WAN.
- Trang WAN cho phép chọn DNS tự động, Cloudflare, Google, AdGuard DNS, Quad9 hoặc tự nhập. Mục tiện ích DNS tạo cấu hình dnsmasq cho AdGuard DNS, Cloudflare hoặc Google. Chỉ AdGuard trong ba cấu hình này nhằm lọc quảng cáo. Kiểm tra xung đột với máy chủ DNS đã đặt và các thiết bị dùng DNS riêng. Lịch khởi động lại dùng Cron theo giờ router. Các công cụ này tạo văn bản để người quản trị xem và dán vào trang tương ứng.
- Giới hạn băng thông theo IPv4 dành cho Router, không hỗ trợ AP, IPv6 và thiết bị đổi IP. Đặt IP tĩnh trong DHCP, tắt tăng tốc NAT trong WAN, không chạy bộ quản lý QoS khác. Nhập mỗi dòng dạng 192.168.2.50,20000,5000 để giới hạn tải xuống 20 và tải lên 5 Mbit/s. Nhập trực tiếp tại WAN rồi nhấn Áp dụng. Nếu trước đây đã gọi mrqos từ post_wan_script.sh, sao lưu kịch bản và bỏ riêng dòng gọi đó để tránh thiết lập hai lần. Kiểm tra bộ đếm bằng tc -s class show dev br0 và iptables -t mangle -L MRPRO_UP -nv. Khi quy tắc tường lửa được nạp lại, có thể cần nối lại WAN. Để gỡ, xóa quy tắc trên WAN và áp dụng. Tắt tăng tốc có thể giảm thông lượng.
- NAT phần cứng và QoS là hai lựa chọn vận hành. Không tăng xung nhịp CPU. Tốc độ phụ thuộc đường truyền, thiết bị và driver.

## Kiểm tra trước khi dùng

Bản build kiểm tra bố cục phân vùng nguồn, dung lượng tối đa 0xF70000 (16.187.392 byte), magic, Linux/MIPS/LZMA, mã MI-MINI, CRC32 header và payload, offset và kích thước SquashFS, sau đó giải nén kiểm tra các tệp. SHA-256 giúp kiểm tra bản tải về. Những kiểm tra này không chứng minh router khởi động được hoặc WebUI ICBM chấp nhận định dạng đó.

| Phân vùng | Vị trí | Kích thước |
|---|---:|---:|
| Bootloader | 0x000000 | 0x030000 |
| Config | 0x030000 | 0x010000 |
| Factory | 0x040000 | 0x010000 |
| Firmware | 0x050000 | 0xF70000 |
| Storage | 0xFC0000 | 0x040000 |

Giữ riêng bản sao lưu gốc. Không đưa file dump, khóa VPN hay cấu hình cá nhân lên kho công khai. Trước khi nạp phải xác minh truy cập được cứu hộ Breed và có phương án phục hồi tương thích. Không ghi đè Bootloader, Config hay Factory bằng ảnh firmware. Không nạp bản dump thô qua WebUI. Kernel dòng 3.4 cũ, cần đánh giá riêng trước khi dùng làm gateway chính.

## Kiểm thử cho người phát triển

- Xem các bước cài đặt Ubuntu 24.04 và dựng toolchain trong .github/workflows/firmware.yml. Dùng bản checkout sạch ở work. Chạy bash tools/build.sh từ thư mục dự án sau khi đã dựng toolchain. Script biến đổi cây work tại chỗ.
- Chạy python3 tools/test.py work để thử header và lỗi dữ liệu với mkimage. Chạy python3 tests/qos.py để mô phỏng lệnh tc và iptables trong thư mục tạm.
- Để kiểm tra trang quản trị với dữ liệu mô phỏng, cài Playwright bằng python3 -m pip install playwright rồi python3 -m playwright install chromium và chạy python3 tests/dashboard.py work/check/www.
- Trên router thử nghiệm, kiểm tra khởi động, DHCP, LAN, WAN, hai radio, WiFi khách, USB, lưu cấu hình, QoS hai chiều, kết nối lại WAN và VPN. Ghi lại phiên bản và kết quả riêng. Chưa có kết quả thử phần cứng trong dự án.
