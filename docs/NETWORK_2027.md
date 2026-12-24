# Thử nghiệm tốc độ MI-MINI 2027

So sánh với Build 5, commit 67c36d4. Các thay đổi này chưa có số đo trên máy thật. Không dùng kết quả mô phỏng để suy ra Mbps.

## Khi chọn ưu tiên tốc độ

Vào WAN, chọn Ưu tiên tốc độ rồi Áp dụng. Padavan dùng hw_nat_mode=4 để cho phép các luồng IPv4 TCP và UDP đủ điều kiện trên LAN và WiFi đi qua bộ tăng tốc của MT7620. Đây cũng là mặc định khi thiết lập mới. Danh sách giới hạn được giữ nhưng tạm dừng. Chế độ này không tăng tốc tất cả luồng, đặc biệt khi dùng VPN hoặc cầu nối.

Trong kernel, ngưỡng xét chuyển luồng sang phần cứng giảm từ 20 xuống 12 gói/giây. Đây là thử nghiệm với luồng tốc độ thấp và vừa. Các luồng lớn thường đã vượt cả hai ngưỡng. Có thể tăng số mục dùng trong bảng NAT. Giữ bảng 16K, thời gian hết hạn và giới hạn công suất, không đổi bộ nạp hoặc xung CPU.

## Khi cần giới hạn tốc độ

Ở WAN, chọn Giới hạn từng máy, đặt IP cố định và nhập giới hạn hai chiều theo kbit/s. Nhấn Áp dụng. Mỗi lớp HTB dùng hàng đợi FQ-CoDel tối đa 64 gói, chia thành 64 nhóm luồng trên mỗi chiều. Mục tiêu là giảm thời gian chờ của luồng tương tác khi thiết bị đó đang tải nặng. Nếu tc không gắn được hàng đợi, giữ HTB. Không tác động đến thiết bị ngoài danh sách. Không bật đồng thời với NAT phần cứng.

## WiFi

Trên WiFi 5 GHz, chọn Ưu tiên tốc độ để thử 20/40/80 MHz khi ở gần router. Trên 2,4 GHz, lựa chọn tương ứng là 20/40 MHz. Giảm nhiễu chọn 20 MHz. Tốc độ còn phụ thuộc kênh khả dụng và máy khách. Hoàn tác khôi phục độ rộng khi mở trang trước khi áp dụng. Không đổi mã vùng, công suất, SSID hoặc bảo mật. Nếu thu và phát trên cùng radio, hai chiều cùng chia sẻ thời gian phát sóng. Thử thu và phát ở hai băng tần khác nhau nếu phù hợp.

## Đo đối chứng

1. Giữ cố định vị trí, kênh, máy khách, máy chủ và dây mạng. Kiểm tra liên kết Ethernet 100 Mbps song công toàn phần. Tách bài đo LAN nội bộ và bài đo qua WAN. Dùng máy chủ iperf3 riêng trong mạng thử nghiệm, không chạy máy chủ trên router.
2. Đo mỗi chiều 30 giây với 1 và 4 luồng TCP, lặp lại 3 lần. Ghi trung vị Mbps, ping khi rảnh và khi tải, độ trễ p95, CPU và RAM. Đo riêng mạng dây, WiFi 5 GHz, 2,4 GHz và kích sóng.
3. So sánh Build 5 và bản mới với cùng chế độ. Khi bật QoS, dùng cùng quy tắc trên cả hai bản và kiểm tra bộ đếm tc. Nếu hiệu năng giảm, giữ cấu hình đã ghi nhận tốt hơn. Chỉ thử firmware sau khi xác minh cứu hộ và bản hoàn tác của chính thiết bị.
