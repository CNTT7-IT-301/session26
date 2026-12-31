# Phân tích và thiết kế: thời lượng xem phổ biến nhất VieON

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lượt xem | Không | `Số phút đã xem: ...` và `Có <n> lượt xem` | Danh sách rỗng: `Có 0 lượt xem` |
| 2. Chọn giải pháp | Chuỗi `1`, `2`, `3` | `Đang dùng <tên>` | `Lỗi: Giải pháp phải là 1, 2 hoặc 3` (giữ giải pháp cũ) |
| 3. Tìm phổ biến nhất | Không | `Phổ biến nhất: <m> phút, <c> lượt (<tên>)` | Rỗng: `Chưa có lượt xem nào`. Bẫy 1 (hòa 12 và 45): 12. Bẫy 2 (`45 45 3`): 45 |
| 4. Thêm lượt xem | Số nguyên 1..45 | `Đã thêm lượt xem thứ <k>: <m> phút` | `Lỗi: Số phút phải là số nguyên từ 1 đến 45` |
| 5. Kiểm chứng | Hạt giống 0..9999, số bộ 1..5000 | Đạt mọi tính chất, hoặc số bộ vi phạm và bộ đầu tiên | `Lỗi: Hạt giống phải là số nguyên từ 0 đến 9999`; `Lỗi: Số bộ phải là số nguyên từ 1 đến 5000`. Bẫy 4: cùng hạt giống cùng kết quả |
| 6. Đo so sánh | Không | Bảng ms với n = 500, 1.000, 2.000 | Bẫy 5: giải pháp 2 đếm một lượt, không gọi `count` |
| 7. Thoát | Không | `Tạm biệt!` | Ctrl+C hoặc hết dữ liệu nhập cũng thoát êm |

Chọn menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.`

Bẫy 3 (danh sách rỗng) chỉ xảy ra khi gọi hàm trực tiếp hoặc trong kiểm chứng, vì menu bắt đầu với 10 lượt xem và không có chức năng xóa.

## 2. Luồng chương trình

```
minutes <- make_minutes(); giải pháp <- 2
lặp:
    in menu; đọc lựa chọn
    1: in danh sách và số lượt
    2: đọc mã; choose(mã); đổi giải pháp
    3: m <- giải pháp(bản sao minutes); nếu None thì báo chưa có, ngược lại in m và số lượt
    4: đọc số phút (1..45); thêm vào cuối
    5: đọc hạt giống, số bộ; property_check(giải pháp, ...); in kết quả
    6: benchmark(); in bảng
    7: in "Tạm biệt!"; dừng
    khác: báo lựa chọn không hợp lệ
    nếu ValueError: in "Lỗi: <thông báo>", quay lại menu
```

## 3. Hai giải pháp: ý tưởng, hình, mã giả

Dữ liệu mẫu: `45, 12, 45, 3, 12, 30, 12, 45, 3, 44`

### Giải pháp 1: vét cạn

Với từng lượt xem, đếm lại mức đó trên cả danh sách, rồi giữ mức tốt nhất.

```
lượt   mức  đếm lại  tốt nhất (mức, số lượt)
1      45   3        (45, 3)
2      12   3        (12, 3)   hòa, 12 < 45
3      45   3        (12, 3)
4      3    2        (12, 3)
5..10  ...  <= 3     (12, 3)
```

```
best <- None; best_count <- 0
với mỗi value trong minutes:
    count <- số lần value xuất hiện trong minutes
    nếu count > best_count, hoặc (count = best_count và value < best):
        best, best_count <- value, count
trả best
```

### Giải pháp 2: từ điển

Đếm tất cả trong một lượt, sau đó chỉ duyệt các mức khác nhau.

```
Bước 1: {45: 3, 12: 3, 3: 2, 30: 1, 44: 1}
Bước 2: (45,3) -> (12,3) vì hòa và nhỏ hơn -> giữ 12
```

```
counts <- từ điển rỗng
với mỗi value trong minutes: counts[value] <- counts[value] + 1
với mỗi (value, count) trong counts: cập nhật best theo quy tắc như giải pháp 1
trả best
```

## 4. Bốn tính chất và lời giải sai bị bắt

| Tính chất | Lời giải sai bị bắt | Bộ dữ liệu làm lộ |
|---|---|---|
| rỗng phải trả None | Luôn trả 0 | `[]` (trả 0) |
| không có trong dữ liệu | Trả 20 với mọi danh sách khác rỗng | `[1, 4, 2, 1, 2, 1, 2]` (trả 20) |
| chưa phải nhiều nhất | Trả mức lớn nhất `max(minutes)` | `[1, 4, 2, 1, 2, 1, 2]` (trả 4, chỉ có 1 lượt) |
| chưa phải nhỏ nhất trong các mức hòa | Trả phần tử đầu `minutes[0]` | `[2, 1]` (trả 2, đúng là 1) |

## 5. Kiểm chứng bản nháp

Hai hạt giống tự chọn: 31 và 2026. Cả `mode_v1` và `mode_v2` đều đạt trên cùng các bộ này.

| Hạt giống | Số bộ | Kết quả | Nguyên nhân |
|---|---|---|---|
| 31 | 500 | Vi phạm 71/500; bộ đầu `[1, 4, 2, 1, 2, 1, 2]`: chưa phải nhỏ nhất trong các mức hòa | 1 và 2 cùng 3 lượt, bản nháp trả 2 |
| 2026 | 500 | Vi phạm 84/500; bộ đầu `[1, 2, 4, 4, 4, 2, 1, 1]`: chưa phải nhỏ nhất trong các mức hòa | 1 và 4 cùng 3 lượt, bản nháp trả 4 |

**Nguyên nhân lỗi:** điều kiện `counts[value] >= counts[best]` làm mức hòa xét sau thay mức xét trước. Từ điển giữ thứ tự xuất hiện lần đầu, nên bản nháp trả mức hòa có lần xuất hiện đầu tiên muộn nhất, không phải mức nhỏ nhất.

**Vì sao "đã thử, chạy đúng":** trên dữ liệu mẫu, các mức hòa xuất hiện lần đầu theo thứ tự 45 rồi 12, nên bản nháp tình cờ trả 12. Với `[12, 45, 12, 45]` nó trả 45.

## 6. So sánh 5 tiêu chí và số đo

Gọi n là số lượt xem, k là số mức khác nhau (k <= 45 trong bài này).

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²); n=2000: khoảng 22 ms | O(n); n=2000: khoảng 0.07 ms |
| Bộ nhớ phụ | O(1) | O(k) cho từ điển |
| Độ dễ đọc | Ngắn, sát định nghĩa | Hai bước, vẫn rõ ràng |
| Dễ bảo trì | Quy tắc chọn đơn giản, nhưng chậm khi dữ liệu tăng | Tách đếm và chọn, dễ đổi quy tắc hòa |
| Phù hợp bối cảnh | Chỉ hợp danh sách nhỏ, dùng để đối chiếu | Hợp dữ liệu lớn |

| n | Giải pháp 1 (ms) | Tỉ lệ | Giải pháp 2 (ms) | Tỉ lệ |
|---|---|---|---|---|
| 500 | 1.39 | | 0.021 | |
| 1000 | 5.58 | 4.0 | 0.038 | 1.8 |
| 2000 | 22.32 | 4.0 | 0.073 | 1.9 |
| 4000 | 89.02 | 4.0 | 0.144 | 2.0 |

Khi n gấp đôi, giải pháp 1 chậm khoảng 4 lần (đúng O(n²)), giải pháp 2 khoảng 2 lần (đúng O(n)). Dòng n=4000 đo thêm để thấy rõ tỉ lệ.

Phiên bản Python, máy đo: Python 3.12.3, Linux, Intel Xeon 2.10GHz, 1 nhân (máy ảo).

## 7. Lựa chọn

Chọn **giải pháp 2**: cùng kết quả với giải pháp 1, thời gian tăng tuyến tính, bộ nhớ phụ nhỏ vì chỉ có tối đa 45 mức. Giải pháp 1 giữ lại để đối chiếu. Không dùng bản nháp vì sai khi có mức hòa.