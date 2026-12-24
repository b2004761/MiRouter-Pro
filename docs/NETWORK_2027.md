# Thử nghiệm tốc độ MI-MINI 2027

## Sau Build 11 · Kích sóng và thu WiFi 5 GHz

Khi dùng cùng một radio để thu và phát, hai chặng chia sẻ thời gian truyền. Quét mạng cũng có thể làm gián đoạn lưu lượng trên radio đó. Ở **Kích sóng → Thu và phát lại**, chọn mạng, kiểm tra độ rộng nguồn và dùng **Dùng độ rộng kênh gợi ý từ lần quét này** nếu phù hợp. Nhấn **Áp dụng** để lưu. Bỏ chọn sẽ giữ cấu hình độ rộng hiện tại.

Độ rộng nguồn lấy từ thông tin HT và VHT của lần quét. Kết quả 20, 40 hoặc 80 MHz mô tả hoạt động được công bố của điểm phát. Tốc độ PHY và tốc độ ứng dụng thực tế còn phụ thuộc tín hiệu, thiết bị khách và tải mạng. Với nguồn 80 MHz, phần mềm gợi ý 80 MHz nếu tín hiệu đủ mạnh và không thấy mạng mạnh khác trong nhóm kênh. Khi có nhiễu, thử 40 hoặc 20 MHz. Kênh 165 được giới hạn ở 20 MHz. Đây là ước lượng từ danh sách quét, chưa đo mức sử dụng sóng trực tiếp.

Khi kết nối lại, MT76x2 bỏ địa chỉ điểm phát do chính driver chọn cho lần thử trước. Địa chỉ đặt thủ công vẫn được giữ. Bộ giám sát tạm bỏ qua radio đang quét. Với tùy chọn hoàn tác, bốn mẫu có liên kết liên tiếp sẽ xác nhận cấu hình mới. Nếu mất liên kết ngay trước mốc 90 giây, bộ giám sát có thể chờ thêm tối đa 30 giây để phân biệt mất sóng thoáng qua và lỗi kéo dài. Bộ giám sát lấy mẫu mỗi 10 giây nên thời gian thực tế có thể lệch một chu kỳ. Không tắt nguồn hoặc radio trong thời gian thử.

### Đo trên máy thật

1. Lưu cấu hình và tệp Build 11. Quản trị qua LAN. Dùng máy chủ iperf3 nối dây vào router nguồn và máy khách kết nối với MI-MINI qua đúng băng tần cần đo. Không chạy máy chủ trên MI-MINI.
2. Giữ nguyên vị trí và thiết bị. Đo riêng Build 11 và bản mới với cùng thiết lập trước, sau đó mới thử độ rộng được gợi ý. Đo tải lên và tải xuống 30 giây, lặp ba lần, ghi trung vị Mbps và ping khi tải. Ghi thêm RSSI, PHY và CPU. Kiểm tra máy khách thực sự bám MI-MINI.
3. Thử nguồn 5 GHz ở 20, 40 và 80 MHz với kênh được phép. Tắt nguồn WiFi một phút rồi bật lại, thử đổi kênh và chuyển giữa hai điểm phát cùng tên, cùng bảo mật và mật khẩu. Đo cả thời gian kết nối lại WiFi và thời gian có Internet. Thử riêng tình huống tắt Internet mà vẫn giữ WiFi.
4. Đối chiếu với nhật ký trong **Giao diện và tiện ích**. Độ trễ HTTP đo tới trang quản trị. Lưu lượng tăng tốc phần cứng có thể không đi qua đầy đủ bộ đếm của hệ điều hành. Dùng phép đo ngoài router để kết luận.

So sánh với Build 5, commit 67c36d4. Các thay đổi này chưa có số đo trên máy thật. Không dùng kết quả mô phỏng để suy ra Mbps.

## Khi chọn ưu tiên tốc độ

Vào WAN, chọn Ưu tiên tốc độ rồi Áp dụng. Padavan dùng hw_nat_mode=4 để cho phép các luồng IPv4 TCP và UDP đủ điều kiện trên LAN và WiFi đi qua bộ tăng tốc của MT7620. Đây cũng là mặc định khi thiết lập mới. Danh sách giới hạn được giữ nhưng tạm dừng. Chế độ này không tăng tốc tất cả luồng, đặc biệt khi dùng VPN hoặc cầu nối.

Trong kernel, ngưỡng xét chuyển luồng sang phần cứng giảm từ 20 xuống 12 gói/giây. Đây là thử nghiệm với luồng tốc độ thấp và vừa. Các luồng lớn thường đã vượt cả hai ngưỡng. Có thể tăng số mục dùng trong bảng NAT. Giữ bảng 16K, thời gian hết hạn và giới hạn công suất, không đổi bộ nạp hoặc xung CPU.

## Khi cần giới hạn tốc độ

Ở WAN, chọn Giới hạn từng máy, đặt IP cố định và nhập giới hạn hai chiều theo kbit/s. Nhấn Áp dụng. Mỗi lớp HTB dùng hàng đợi FQ-CoDel tối đa 64 gói, chia thành 64 nhóm luồng trên mỗi chiều. Mục tiêu là giảm thời gian chờ của luồng tương tác khi thiết bị đó đang tải nặng. Nếu tc không gắn được hàng đợi, giữ HTB. Không tác động đến thiết bị ngoài danh sách. Không bật đồng thời với NAT phần cứng.

## WiFi

Trên WiFi 5 GHz, chọn Ưu tiên tốc độ để thử 20/40/80 MHz khi ở gần router. Trên 2,4 GHz, lựa chọn tương ứng là 20/40 MHz. Giảm nhiễu chọn 20 MHz. Tốc độ còn phụ thuộc kênh khả dụng và máy khách. Hoàn tác khôi phục độ rộng khi mở trang trước khi áp dụng. Không đổi mã vùng, công suất, SSID hoặc bảo mật. Nếu thu và phát trên cùng radio, hai chiều cùng chia sẻ thời gian phát sóng. Thử thu và phát ở hai băng tần khác nhau nếu phù hợp.

## Kích sóng và kết nối với router WiFi 6

MI-MINI dùng WiFi 5 trên 5 GHz và WiFi 4 trên 2,4 GHz. Với router WiFi 6, dùng SSID cho phép 802.11ac và WPA2-Personal/AES trên 5 GHz. Có thể tạo SSID tương thích riêng để giữ nguyên cấu hình WPA3 của mạng chính. Khi không thấy mạng, kiểm tra radio 5 GHz và thử kênh 36, 40, 44 hoặc 48 nếu được phép tại nơi sử dụng.

Chọn Cân bằng trên 5 GHz để thử 20/40 MHz khi 80 MHz thiếu ổn định. Khi mạng nguồn tự đổi kênh, bật Tự tìm lại kênh rồi Áp dụng. Tùy chọn này dùng chức năng ApCliAutoConnect có sẵn của driver. Nếu nguồn cố định kênh và việc dò kênh gây gián đoạn, bỏ chọn và đặt đúng kênh nguồn. Khi thử Chỉ thu, quản trị qua dây LAN để tránh mất kết nối.

## Build 10 · Thu và phát trên cùng kênh

Ở **Kích sóng → Thu và phát lại**, chọn **Tối ưu thu và phát cùng băng tần**, kiểm tra WPA2-Personal/AES rồi nhấn **Áp dụng**. Tùy chọn bật WMM, xác nhận thông thường và AutoBA với cửa sổ 64 khung trên băng tần đó. Khi chọn Chỉ thu hoặc bỏ đánh dấu, các thông số này không được gửi. Muốn khôi phục giá trị đã thay đổi, chỉnh lại ở WiFi nâng cao. Cấu hình gốc đã bật phần lớn các mục này nên có thể không thấy tốc độ thay đổi. Khi đang kích sóng, đổi giữa hai chế độ trong 15 giây sẽ dùng lại danh sách vừa quét. Bấm lại cùng chế độ để quét mới.

Hai chặng dùng chung thời gian truyền. Xem [giải thích của TP-Link](https://www.tp-link.com/us/blog/2874/how-does-a-wi-fi-extender-work-/) và [khuyến nghị WMM, WPA2/AES của Cisco](https://www.cisco.com/c/dam/en/us/td/docs/voice_ip_comm/cuipph/8821/english/Deployment/8821_wlandg.pdf#page=86). Hãy thử vị trí mà cả hai chặng đều có tín hiệu tốt.

Đổi ngôn ngữ ở trang /Advanced_System_Content.asp. Cài mới dùng VI. Các máy giữ mã EN từ Build 9 sẽ hiển thị tiếng Anh. Chọn Tiếng Việt trong Select WebUI Language để chuyển lại. Không cần xóa cấu hình.

## Khôi phục liên kết từ Build 10

Trong Kích sóng, kiểm tra **Tự kết nối lại khi mất sóng hoặc đổi kênh** rồi nhấn **Áp dụng**. Tùy chọn dùng chung giá trị với **Tự tìm**. Khi chọn chế độ quét lần đầu từ chế độ phát và chưa có tên nguồn, giao diện đánh dấu sẵn. Firmware giữ cấu hình đã lưu khi nâng cấp.

Mỗi băng tần có bộ đếm riêng. Bộ giám sát kiểm tra liên kết mỗi 10 giây. Nếu driver chưa tự khôi phục sau 10 giây kể từ lần phát hiện mất liên kết đầu tiên, router yêu cầu driver tìm lại mạng nguồn. Các lần tiếp theo cách nhau 20, 40 rồi 60 giây. Driver có thể tự kết nối sớm hơn. Chỉ đặt lại thời gian chờ khi liên kết ổn định 30 giây để tránh quét dồn khi sóng chập chờn. Chế độ này không khởi động lại router, không đổi mạng nguồn và không dùng ping Internet làm điều kiện quét.

Để thử trên thiết bị thật, quản trị qua LAN và ghi liên tục độ trễ tới MI-MINI, router nguồn và máy chủ thử nghiệm. Tắt riêng WiFi nguồn khoảng 1 phút rồi bật lại cùng SSID và mật khẩu. Đo thời gian tới khi kết nối lại và khi có IP. Thử lần nữa với kênh nguồn khác được phép, sau đó chỉ ngắt Internet của router nguồn để kiểm tra WiFi vẫn giữ liên kết. Lặp lại trên cả hai băng tần. Quét chủ động có thể làm gián đoạn thiết bị dùng cùng radio.

## Đo đối chứng

1. Giữ cố định vị trí, kênh, máy khách, máy chủ và dây mạng. Kiểm tra liên kết Ethernet 100 Mbps song công toàn phần. Tách bài đo LAN nội bộ và bài đo qua WAN. Dùng máy chủ iperf3 riêng trong mạng thử nghiệm, không chạy máy chủ trên router.
2. Đo mỗi chiều 30 giây với 1 và 4 luồng TCP, lặp lại 3 lần. Ghi trung vị Mbps, ping khi rảnh và khi tải, độ trễ p95, CPU và RAM. Đo riêng mạng dây, WiFi 5 GHz, 2,4 GHz và kích sóng.
3. So sánh Build 5 và bản mới với cùng chế độ. Khi bật QoS, dùng cùng quy tắc trên cả hai bản và kiểm tra bộ đếm tc. Nếu hiệu năng giảm, giữ cấu hình đã ghi nhận tốt hơn. Chỉ thử firmware sau khi xác minh cứu hộ và bản hoàn tác của chính thiết bị.
