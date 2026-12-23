# Kiến trúc MiRouter Pro V2.0 thử nghiệm

Kho Git lưu phần tùy chỉnh. Workflow lấy nilabsent/padavan-ng tại a1004d9be44d1b663ba3116f5ca52120b2f40300 và dựng toolchain MIPS little-endian trong toolchain/out. Chạy tools/prepare.py một lần trên cây sạch. Công cụ dừng nếu bảng phân vùng, template hoặc điểm ghép mã thay đổi. Các profile trong configs thay cho src/profile của Build 6.

## Từ khởi động đến giao diện

Bootloader nạp ảnh Linux. Kernel và trình điều khiển dùng cấu hình MI-MINI. rc khởi tạo NVRAM, mạng và dịch vụ. Giá trị trong user/shared/defaults.c và defaults.h dùng khi thiết lập mặc định. NVRAM cũ có thể giữ mạng LAN và dịch vụ khác. Kiểm tra qua LAN trước khi gắn WAN.

Trình duyệt nhận ASP qua httpd. state.js dùng json_system_status và system_status_data.asp. Biểu đồ tính hiệu CPU giữa hai lần đọc và tỷ lệ RAM dùng trên tổng RAM. Giữ tối đa 60 mẫu trong tab. Chu kỳ 2, 5 hoặc 10 giây. Ẩn tab dừng lịch lấy mẫu hệ thống. Không có yêu cầu mạng bổ sung cho biểu đồ.

## Luồng cấu hình

- Advanced_WMode2g_Content và Advanced_WMode_Content dùng tiền tố rt và wl. Hai endpoint wds_aplist_2g.asp và wds_aplist.asp gọi wl_scan_2g và wl_scan_5g. Chọn mạng điền SSID và kênh vào form gốc. Giá trị mode_x bằng 3 chỉ thu, 4 thu và phát. sta_wisp chọn cầu LAN hoặc WAN khi router hỗ trợ.
- Advanced_WAN_Content gửi IPConnection tới start_apply.htm. httpd/variables.c đăng ký mr_rules với EVM_RESTART_WAN. Hai đường ghi trong web_ex.c kiểm tra chuỗi qua src/rules.h. net_wan.c gọi /sbin/mrqos qua eval của rc với giao diện và sự kiện cố định. Script đọc NVRAM, kiểm tra dữ liệu rồi gọi tc và iptables. Không thực thi nội dung quy tắc như mã lệnh.
- Preset DNS cập nhật wan_dnsenable_x và wan_dns1_x đến wan_dns3_x. dnsmasq tùy chỉnh và DNS riêng trên thiết bị có thể làm thay đổi kết quả. Cần thử phân giải trên mạng thật.

Xem [ghi chú nền](PADAVAN.md) và [kết quả kiểm tra](COMPATIBILITY.md).
