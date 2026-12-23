# Padavan-NG trên Xiaomi MI-MINI

Ghi chú phát triển MiRouter Pro 1.0 · 23/12/2026 · Design by Trường

## Kết quả đã xác minh

[Build 6](https://github.com/b2004761/MiRouter-Pro/actions/runs/51289372157) dùng [mã tùy chỉnh dbed195](https://github.com/b2004761/MiRouter-Pro/tree/dbed195d36251efce05148991c10ac1b18659c08) và [Padavan-NG a1004d9](https://github.com/nilabsent/padavan-ng/tree/a1004d9be44d1b663ba3116f5ca52120b2f40300). Mã board là MI-MINI, họ MT7620, target XIAOMI. Dùng đúng cấu hình này khi tái tạo.

| Phép kiểm tra | Kết quả |
|---|---|
| ZIP tải lại từ GitHub | 7.505.418 byte, SHA-256 trùng digest của Actions |
| TRX trong ZIP | 7.549.185 byte, đúng MI-MINI, Linux MIPS LZMA, CRC header và payload đạt |
| SHA-256 của TRX | `297f8150a724892d04e1efe2a44485b6cdf9ddbc118854cc656ade7a3241306c` |
| SquashFS | Giải nén được ở byte 1.133.616 tính từ đầu TRX |
| Module trong ảnh | rt2860v2_ap, mt76x2_ap, sch_htb, cls_u32, xt_CLASSIFY, wireguard |
| Chromium dùng www giải nén | Hai trang WiFi và trang tiện ích ở 360 và 1.100 px, dữ liệu trạng thái mô phỏng |
| Áp dụng cấu hình | Bốn lần bắt POST cục bộ, SSID thay đổi và lịch phát giữ nguyên trên hai băng tần |
| Chưa thử | Boot, cứu hộ, driver trên thiết bị, ghi NVRAM, lưu sau khởi động lại, hiệu năng WiFi và QoS |

Các đường dẫn bên dưới tính từ trunk của bản Padavan-NG đã ghim, trừ các liên kết tới MiRouter Pro.

## 1. Tách phần giao diện khỏi xử lý trên router

- [Công cụ ghép mã](../tools/prepare.py) chèn [thanh điều hướng](../src/classic.js) vào state.js và [CSS](../src/classic.css) vào bootstrap/css/main.css. [Bộ chọn màu](../src/theme.js) dùng localStorage. Màu chỉ áp dụng trong cùng trình duyệt và địa chỉ web. Không ghi NVRAM khi chọn màu.
- [Trang tiện ích](../src/MiRouter.asp) dùng chung show_banner, show_menu và show_footer. Các trang WiFi vẫn dùng biểu mẫu gốc. Mở Advanced_Wireless2g_Content.asp cho 2.4 GHz và Advanced_Wireless_Content.asp cho 5 GHz. Điểm vào mặc định vẫn là bản đồ mạng index.asp.
- [Bản dịch](../src/vi.txt) thay 275 khóa trong EN.footer. Còn văn bản tiếng Anh ở trang nâng cao. Khi thêm bản dịch, kiểm tra cả dấu nháy trong chuỗi JavaScript, nội dung trợ giúp và độ rộng trên điện thoại. Không thay các giá trị option, tên biến hoặc chuỗi lệnh mà backend so sánh.

## 2. Điều gì xảy ra khi nhấn Áp dụng

| Tầng | Điểm đọc mã | Hành vi |
|---|---|---|
| Web | [Trang 2.4 GHz](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/www/n56u_ribbon_fixed/Advanced_Wireless2g_Content.asp) và [trang 5 GHz](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/www/n56u_ribbon_fixed/Advanced_Wireless_Content.asp) | applyRule kiểm tra dữ liệu, ghép ngày giờ, đặt action_mode và gửi tới /start_apply.htm qua hidden_frame |
| HTTP | [start_apply.htm](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/www/n56u_ribbon_fixed/start_apply.htm) | Gọi update_variables, asus_nvram_commit, notify_services theo thứ tự |
| Biến | [variables.c](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/httpd/variables.c) | rt_ssid và rt_radio_x thuộc WIFI2. wl_ssid và wl_radio_x thuộc WIFI5 |
| Lưu | [web_ex.c](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/httpd/web_ex.c) | nvram_commit_safe bỏ qua ghi tự động nếu nvram_manual bằng 1. Kiểm tra lưu qua khởi động lại ở cả hai chế độ |
| Dịch vụ | [rc.c](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/rc/rc.c), [net_wifi.c](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/rc/net_wifi.c), [ralink.c](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/rc/ralink.c) | Tùy thay đổi, cập nhật lịch, điều khiển radio hoặc khởi động lại băng tần tương ứng. Kiểm tra lịch trước khi bật |

Khi phát triển, ưu tiên giữ nguyên action, target, sid_list, current_page và callback gốc. Chỉ kiểm tra kết quả hiển thị chưa chứng minh được cấu hình đã ghi xuống Flash. Thử bằng dây LAN để tránh mất phiên khi đổi SSID.

## 3. Cầu nối, kích sóng và băng thông

[Kernel cho MI-MINI](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/configs/boards/XIAOMI/MI-MINI/kernel-3.4.x.config) bật APCLI và WDS cho cả hai driver. [build_firmware.sh](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/build_firmware.sh) chọn rt2860v2 dòng 2.7 cho cấu hình hiện tại và mt76x2 dòng 3.0 theo cờ kernel. Đổi riêng số phiên bản trong profile chưa đủ để đổi driver 5 GHz.

- **Cùng mạng LAN**. Trang [WMode 2.4 GHz](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/www/n56u_ribbon_fixed/Advanced_WMode2g_Content.asp) dùng rt_sta_wisp=0 cho LAN bridge. Kiểm tra máy khách có nhận đúng DHCP từ mạng chính, tránh hai máy chủ DHCP cùng mạng. Thử truy cập thiết bị nội bộ qua cả hai băng tần.
- **WISP**. Với rt_sta_wisp=1, [net_wan.c](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/rc/net_wan.c) xử lý đường lên WiFi như WAN. Chọn mạng con LAN khác mạng cấp trên. Kiểm tra việc lấy lại IP sau khi tắt rồi bật điểm phát gốc. 5 GHz dùng nhóm biến wl_ tương ứng.
- **Giới hạn IP**. [net.c](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/rc/net.c) kiểm tra hw_nat_mode. [mrqos](../src/mrqos) yêu cầu giá trị 2 để tắt tăng tốc trước khi tạo hàng đợi HTB. Thử tải xuống và tải lên độc lập giữa hai máy, xem bộ đếm cả hai chiều. Lưu lượng IPv6 và chế độ AP nằm ngoài phạm vi bộ giới hạn hiện tại.
- **DNS và lịch**. Trang tiện ích chỉ sinh văn bản để quản trị viên xem và áp dụng. Đề xuất tiếp theo là nối vào biểu mẫu DHCP và Cron hiện hữu, xem trước phần thay đổi và giữ nguyên cấu hình do người dùng tự viết.

## 4. Vì sao Kernel thay đổi kích thước

[Sơ đồ Flash](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/configs/boards/pt_ralink_16m.config) đặt Firmware tại 0x050000, dài 0xF70000, kết thúc ngay trước Storage ở 0xFC0000. Bootloader, Config và Factory nằm trước Firmware. Ảnh số 6 còn dư 8.638.207 byte trong vùng này. Phần dư không tự trở thành dung lượng ghi tệp.

[mkimage](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/tools/mkimage/mkimage.c) lưu vị trí RootFS trong ih_ksz của header. [mtdsplitter](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/linux-3.4.x/drivers/mtd/mtdsplitter.c) đọc trường 32 bit big-endian ở byte 60 rồi tìm magic của RootFS. Vì vậy mốc 0x114C30 của bản số 6 khác 0x116830 quan sát được ở bản ICBM là bình thường. Không cố ghép RootFS mới theo độ dài Kernel cũ. Firmware_Stub bao phủ cả Kernel và RootFS.

[upload.c](https://github.com/nilabsent/padavan-ng/blob/a1004d9be44d1b663ba3116f5ca52120b2f40300/trunk/user/httpd/upload.c) của Padavan-NG kiểm tra magic, mã board ở byte 36, kích thước tối thiểu 2 MiB cộng header, giới hạn MTD và CRC. [Bộ kiểm tra hiện tại](../tools/verify.py) kiểm tra thêm kiểu ảnh và SquashFS, nhưng chưa áp cùng ngưỡng tối thiểu trong hàm verify. Build 6 vượt ngưỡng này. Không có mã WebUI ICBM để xác nhận bộ nạp của nó chấp nhận ảnh. Chuỗi Breed trong bản đọc bootloader chưa chứng minh cứu hộ hoạt động.

## 5. Thứ tự phát triển đề xuất

1. **Khả năng phục hồi**. Xác minh truy cập cứu hộ qua LAN và quy trình hoàn nguyên đúng model trước khi nạp. Giữ bản sao lưu riêng. Không đăng cấu hình thật, khóa VPN hoặc dữ liệu Factory lên GitHub.
2. **Kiểm thử tự động**. Thêm kiểm tra ngưỡng ảnh tối thiểu ở cách gọi CLI cho ảnh thật. Giữ fixture nhỏ cho test parser. Kiểm thử POST bằng dữ liệu mô phỏng và chạy kiểm thử trình duyệt từ www đã giải nén. Chặn xuất artifact khi thiếu module bắt buộc.
3. **Kích sóng**. Làm trình thiết lập dùng biểu mẫu WMode gốc, phân biệt LAN bridge và WISP, cảnh báo trùng mạng con trước khi lưu. Kiểm tra mất sóng, khôi phục và lưu lịch sau khi khởi động lại.
4. **Độ bền**. Đo RSSI, tốc độ hai chiều, độ trễ và RAM ở cùng vị trí, cùng kênh, cùng máy khách, với NAT phần cứng bật rồi tắt. So sánh với ICBM trước khi công bố hiệu năng.

Kernel 3.4.113 không nằm trong [danh sách longterm của kernel.org](https://www.kernel.org/category/releases.html). Bản build mới không tự giải quyết việc bảo trì kernel cũ. Chỉ nên đánh giá trên mạng thử nghiệm cô lập và giữ quản trị WAN tắt.
