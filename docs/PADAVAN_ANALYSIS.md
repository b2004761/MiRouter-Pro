# So sánh nguồn

Đối chiếu có chọn lọc script build, template, mã xử lý và lịch sử ngắn tại các revision dưới đây. Chưa kiểm toán toàn bộ cây nguồn hay biên dịch từng fork.

| Nguồn | Dấu vết và quyết định |
|---|---|
| [MiRouter Pro](https://github.com/b2004761/MiRouter-Pro/tree/1b38c4d) | 1acbc97 thêm kiểm tra ảnh và QoS. 72cf583 thêm màu và nhãn. dbed195 phục hồi Classic. 1b38c4d ghi lại Build 6. Giữ cách ghép mã có kiểm tra vị trí thay thế. |
| [andy-padavan](https://github.com/andy-padavan/rt-n56u/blob/32a93db402/trunk/build_firmware) | build_firmware ghép thư mục board trực tiếp theo product ID, khác cấu trúc vendor của NG. Các commit gần mốc đọc sửa relay và quản lý bộ nhớ. Dùng để đối chiếu, chưa chuyển patch kernel. |
| [hanwckf](https://github.com/hanwckf/rt-n56u/blob/23387b278a/trunk/build_firmware_modify) | build_firmware trỏ build_firmware_modify, nạp toolchain.inc. 55a1bd6584 đổi cách chấp nhận RSSI bằng 0. Không suy ra hai radio của R1CM có cùng hành vi. |
| [dm38](https://gitlab.com/dm38/padavan-ng/-/blob/33e29f50bb638b7675e0c27375033050b31115f8/trunk/build_firmware.sh) | Có cấu trúc vendor/product và toolchain/out tương tự. c992170 thêm regex dnsmasq, 289c95a đổi bản vá IPv6. Cần thử phân giải A và AAAA trước khi chuyển bản vá. |
| [00575](https://github.com/00575/padavan/blob/b8a14db3a5/.github/workflows/Test.yml) | Workflow tại mốc đọc clone nhánh mới nhất từ a0575 rồi tải toolchain. Tách bước build hữu ích nhưng khó tái tạo chính xác. Giữ commit nền cố định. |
| [nilabsent](https://github.com/nilabsent/padavan-ng/tree/a1004d9be44d1b663ba3116f5ca52120b2f40300) | 98dcedbd4d sửa Makefile libc và a1004d9be4 sửa build doh_proxy. Chọn làm nền do khớp board, API và Build 6. Chưa bật DoH chỉ dựa trên lịch sử này. |
| [OpenWrt](https://github.com/openwrt/openwrt/blob/7726c4ac31/target/linux/ramips/image/mt7620.mk) | xiaomi_miwifi-mini khai báo mt7620a, kmod-mt76x2, kmod-usb2 và IMAGE_SIZE 15872k. Lớn hơn ngân sách 15808 KiB đúng 64 KiB. Không nhập giới hạn hay module nhị phân đó. |

## Những điểm cần kiểm chứng tiếp

Giữ nguyên kernel, proprietary driver và toolchain của commit đã ghim. Trước khi đổi BusyBox, dnsmasq, Dropbear, OpenSSL hay WireGuard cần đối chiếu ABI, phụ thuộc libc, dung lượng sau nén và dịch vụ thực sự khởi chạy. Một kernel mới cần bộ driver, module NAT, nhận dạng flash và thử boot riêng. Lịch sử commit ngắn không đủ để đánh giá an toàn phiên bản.

Bảng quét hiện trả phần trăm tín hiệu. Không quy đổi tuyến tính sang dBm. Bản V2 bổ sung trường bảo mật và W-Mode theo [đối chiếu RT-AC1200](RT_AC1200.md). Trình hỗ trợ không tự quyết định kiểu mã hóa hay tự động đổi kênh định kỳ. Xem [luồng cấu hình](ARCHITECTURE.md).
