# Bố cục Flash và khôi phục

| Vùng | Bắt đầu | Số byte hex |
|---|---:|---:|
| Bootloader | 0x000000 | 0x030000 |
| Config | 0x030000 | 0x010000 |
| Factory | 0x040000 | 0x010000 |
| Firmware_Stub | 0x050000 | 0xF70000 |
| Storage | 0xFC0000 | 0x040000 |

mtd6 bao trùm mtd3 và mtd4. Không cộng lại hai lần. Kernel và RootFS chia tại offset tương đối trong header, không cố định theo ảnh cũ. Ảnh .trx dùng header uImage 64 byte, magic 0x27051956. Đọc độ dài payload big-endian tại byte 12, mã board tại 36 và offset SquashFS tại 60. CRC header tính với trường CRC của header đặt bằng 0. CRC payload tính đúng phạm vi khai báo.

## Đối chiếu ICBM

Bản đọc mtd6 dài 16.187.392 byte. Phân tích trong bộ nhớ theo header cho ảnh 11.002.046 byte. CRC header và payload hợp lệ. SquashFS 4.0 tại 0x116830, bytes_used bằng 9.861.262. Phần ngoài ảnh là 5.185.346 byte. Chưa giải nén toàn bộ ICBM. Công cụ phát hành từ chối file có dữ liệu thừa hoặc dưới 2 MiB cộng header. Không cắt ảnh build để vừa phân vùng.

## Sao lưu và hoàn tác

Giữ hai bản sao độc lập của Bootloader, Config, Factory, Firmware và Storage theo từng thiết bị. Lập SHA-256, so sánh với lần đọc thứ hai, kiểm tra dung lượng và lưu riêng tư. Không chia sẻ Config, Factory, khóa hoặc MAC. Không dùng bản ghi thô mtd6 như tệp nâng cấp. Không khôi phục NVRAM chéo phiên bản khi chưa kiểm tra.

Mốc Git trước V2 là 1b38c4d. Mã Build 6 là dbed195. Cả hai chỉ là mốc mã nguồn. Khi gặp lỗi, ngắt WAN, dùng LAN kiểm tra IP đã lưu. Nếu thiết bị không khởi động, chỉ dùng phương thức cứu hộ đã kiểm chứng cho đúng máy và ảnh tương thích đã xác minh, giới hạn ghi ở Firmware. Dừng nếu giao diện không phân biệt vùng ghi. Không thử ghi toàn chip.
