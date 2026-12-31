# Phân tích và thiết kế: bảng test điểm thưởng Co.opmart
 
## 1. Input / Output
 
| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng | Không có | Mỗi dòng `<k>. <số tiền> -> <điểm> điểm`, cuối cùng `Có <n> dòng test` | Không có |
| 2. Thêm dòng | Một chuỗi gồm số tiền (int, 0 đến 100.000.000, được viết dấu chấm) và điểm (int, 0 đến 20.000) | `Đã thêm dòng <k>: <số tiền> -> <điểm> điểm` | `Lỗi: Dòng test gồm số tiền và điểm mong đợi`; `Lỗi: Số tiền phải là số nguyên từ 0 đến 100000000`; `Lỗi: Điểm mong đợi phải là số nguyên từ 0 đến 20000`; `Lỗi: Số tiền đã có trong bảng: <số tiền>` |
| 3. Chạy bản đang chạy | Không có | Từng dòng `ĐẠT`/`SAI` và dòng tổng kết `Bản đang chạy: ...` | Dòng test viết sai (`10000 2`) bị báo `SAI` |
| 4. Chạy bản mới | Không có | Từng dòng `ĐẠT`/`SAI` và dòng tổng kết `Bản mới: ...` | Hàm báo lỗi: thực tế ghi `lỗi ValueError`, tính `SAI`, chạy tiếp |
| 5. Thoát | Không có | `Bảng có <n> dòng test. Tạm biệt!` | Không có |
 
Chọn menu ngoài 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`
 
Các bẫy:
 
| Bẫy | Input | Output |
|---|---|---|
| 1. Hàm báo lỗi | Chạy bản mới với dòng 0đ | `thực tế lỗi ValueError \| SAI`, các dòng sau vẫn chạy |
| 2. Thiếu dòng biên | Bỏ dòng 0đ, chạy bản mới | 4/4 đạt dù hàm vẫn sai; thêm `500000 100` thì lộ lỗi |
| 3. Dòng test sai | Thêm `10000 2`, chạy bản đang chạy | Dòng đó `SAI` (đúng ra là 1 điểm). Dòng trùng 10.000đ có sẵn sẽ bị từ chối, nên chỉ thêm được khi bảng chưa có mốc này |
| 4. Số tiền trùng | `500.000 50` khi đã có 500000 | `Lỗi: Số tiền đã có trong bảng: 500.000đ`, bảng không đổi |
| 5. Bảng lớn | 20.000 lần thêm, bảng 100.000 dòng | Xong trong 2 giây |
 
## 2. Luồng chương trình
 
1. Tạo `cases = make_cases()` và `amounts` là tập số tiền trong `cases`.
2. Lặp: in menu, đọc lựa chọn.
   - `1`: in từng dòng và tổng số dòng.
   - `2`: đọc chuỗi, gọi `add_case` (tách và kiểm tra dữ liệu, kiểm tra trùng, thêm vào cả `cases` và `amounts`).
   - `3` / `4`: gọi `show_run` với `points_v1` / `points_v2`.
   - `5`: thoát vòng lặp.
   - Khác: báo lựa chọn không hợp lệ.
3. Gặp `ValueError` thì in `Lỗi: <thông báo>` rồi quay lại menu.
4. In lời tạm biệt.
 
## 3. Chạy tay hai bản
 
| Số tiền | points_v1 | points_v2 | Bản mới đúng yêu cầu? |
|---|---|---|---|
| 0đ | 0 | lỗi ValueError | **Sai** |
| 9.999đ | 0 | 0 | Đúng |
| 10.000đ | 1 | 1 | Đúng |
| 499.999đ | 49 | 49 | Đúng |
| 500.000đ | 100 | 50 | **Sai** |
| 500.001đ | 100 | 100 | Đúng |
 
Hai chỗ sai của bản mới:
 
- `if amount <= 0` báo lỗi cả với hóa đơn 0đ, trong khi 0đ phải được 0 điểm.
- `if amount > 500000` bỏ sót đúng mốc 500.000đ, phải là `>=`.
 
## 4. Nhóm biên và dòng test
 
| Nhóm biên | Dòng test (số tiền, điểm) | Có trong bảng ban đầu? |
|---|---|---|
| Số nhỏ nhất | (0, 0) | Có |
| Ngay dưới mốc 1 điểm | (9999, 0) | Có |
| Đúng mốc 1 điểm | (10000, 1) | Có |
| Ngay trên mốc 1 điểm | (10001, 1) | Không, nên thêm |
| Ngay dưới mốc nhân đôi | (499999, 49) | Có |
| Đúng mốc nhân đôi | (500000, 100) | Không, **cần thêm** |
| Ngay trên mốc nhân đôi | (500001, 100) | Không, nên thêm |
| Số lớn nhất | (100000000, 20000) | Không, nên thêm |
 
## 5. Vì sao bắt lỗi trong run_table; vì sao dùng tập amounts
 
**Bắt lỗi:** hàm được kiểm thử có thể sai theo cách báo lỗi. Nếu `run_table` không bắt, chương trình dừng ngay ở dòng đó và các dòng sau không được kiểm tra. Với `points_v2`, dòng đầu (0đ) đã báo lỗi, nên sẽ không thấy được kết quả nào. Bắt lỗi giúp ghi nhận dòng đó là `SAI` và chạy tiếp.
 
**Tập `amounts`:** kiểm tra `x in set` tốn thời gian trung bình không đổi, O(1), còn duyệt list tốn O(n). Với 20.000 lần thêm vào bảng ban đầu rỗng, duyệt list cần tổng cộng khoảng 200 triệu phép so sánh, còn dùng tập chỉ cần khoảng 20.000 lần tra cứu.
 