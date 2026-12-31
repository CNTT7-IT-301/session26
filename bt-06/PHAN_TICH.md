# Phân tích và thiết kế: đếm bước tìm giá vé Traveloka

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | Không có | Dãy giá, rồi `Có 10 chuyến` | Không có |
| 2. Tìm giá | Giá (số nguyên 1–99999) | `Giá <g>: tuần tự <kết quả> sau <a> bước \| nhị phân <kết quả> sau <b> bước` | Sai dữ liệu: `Lỗi: Giá vé phải là số nguyên từ 1 đến 99999`. Giá trùng 1250: cả hai ra vị trí 5. Giá 1000: `không có` (10 bước và 4 bước). Danh sách rỗng: hàm trả `(-1, 0)` |
| 3. Bảng số bước | 2–6 số nguyên, gấp đôi dần, số đầu 1–1000000 | Mỗi n một dòng, rồi dòng `Gấp đôi n: ...` | `Lỗi: Cần từ 2 đến 6 kích thước`; `Lỗi: Kích thước đầu phải là số nguyên từ 1 đến 1000000`; `Lỗi: Mỗi kích thước phải gấp đôi kích thước trước: cần <n>` |
| 4. Thoát | Không có | `Tạm biệt!` | Chọn ngoài 1–4: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Lặp: in menu, đọc lựa chọn.
2. Chọn 1: lấy `make_prices()`, in danh sách và số chuyến.
3. Chọn 2: đọc giá, `parse_price`, chạy `linear_steps` và `binary_steps`, in kết quả.
4. Chọn 3: đọc chuỗi, `parse_sizes`, `step_table`, in bảng và so sánh hai dòng cuối.
5. Chọn 4 (hoặc hết dữ liệu nhập, Ctrl+C): in `Tạm biệt!`, dừng.
6. Gặp `ValueError`: in `Lỗi: <thông báo>`, quay lại menu.

## 3. Chạy tay binary_steps

| Giá cần tìm | Bước | lo | hi | mid | prices[mid] | Nhánh |
|---|---|---|---|---|---|---|
| 1250 | 1 | 0 | 10 | 5 | 1250 | hi = 5 |
| 1250 | 2 | 0 | 5 | 2 | 950 | lo = 3 |
| 1250 | 3 | 3 | 5 | 4 | 1250 | hi = 4 |
| 1250 | 4 | 3 | 4 | 3 | 1120 | lo = 4 |
| 1000 | 1 | 0 | 10 | 5 | 1250 | hi = 5 |
| 1000 | 2 | 0 | 5 | 2 | 950 | lo = 3 |
| 1000 | 3 | 3 | 5 | 4 | 1250 | hi = 4 |
| 1000 | 4 | 3 | 4 | 3 | 1120 | hi = 3 |

- Giá 1250: dừng với lo = hi = 4, `prices[4] = 1250`, in vị trí 5.
- Giá 1000: dừng với lo = hi = 3, `prices[3] = 1120` khác 1000, nên `không có`.

## 4. Vì sao ra vị trí đầu tiên

Trong suốt vòng lặp: mọi phần tử bên trái `lo` đều **nhỏ hơn** target, mọi phần tử từ `hi` trở đi đều **lớn hơn hoặc bằng** target. Khi gặp đúng giá cần tìm, ta đặt `hi = mid` và tiếp tục tìm bên trái. Khi `lo == hi`, đó là phần tử đầu tiên >= target.

Nếu đổi thành `<=`, vòng lặp dừng ở phần tử đầu tiên **lớn hơn** target, tức ngay sau bản sao cuối cùng (với 1250 là chỉ số 7, giá 1490). Phép kiểm tra `prices[lo] == target` sẽ sai, nên hàm trả -1 cho cả những giá có trong danh sách.

## 5. Bảng số bước và kết luận độ phức tạp

| n | Tuần tự | Nhị phân |
|---|---|---|
| 1000 | 1000 | 9 |
| 2000 | 2000 | 10 |
| 4000 | 4000 | 11 |
| 8000 | 8000 | 12 |

- **Tuần tự: O(n).** n gấp đôi thì số bước gấp đôi, vì trường hợp xấu nhất phải xem hết mọi phần tử.
- **Nhị phân: O(log n).** n gấp đôi thì chỉ thêm 1 bước, vì mỗi bước loại khoảng một nửa đoạn còn lại.
- **Đếm bước và đo thời gian:** số bước chỉ phụ thuộc thuật toán và dữ liệu nên máy nào cũng ra như nhau. Thời gian còn phụ thuộc CPU, bộ nhớ, phiên bản Python và các chương trình đang chạy cùng.