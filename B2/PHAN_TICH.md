# Phân tích lỗi: đếm số bước trong báo cáo doanh thu

## 1. Các dòng lệnh của total_revenue và số lần chạy

| Dòng lệnh | Số lần chạy với n đơn |
|---|---|
| `total = 0` | 1 |
| `total += order["amount"]` | n |
| `return total, steps` | 1 |

Tổng số bước: f(n) = n + 2

Dòng mà biến steps hiện đang đếm: Trong code cũ `steps` khởi tạo bằng 0 và chỉ có một dòng `steps += 1` đặt ngoài vòng lặp ngay trước `return` (tương ứng 1 bước của dòng `return total, steps`), còn dòng `total = 0` và n lần chạy dòng `total += order["amount"]` đều chưa được đếm.

## 2. Vị trí đúng của steps += 1

Đặt `steps += 1` ở ngoài vòng lặp thì nó chỉ chạy đúng 1 lần, dù n là 10 hay 1.000 đơn.

Để đếm đúng theo từng lượt lặp, phải đặt một lệnh `steps += 1` thụt vào bên trong thân vòng `for` (ngay dưới dòng `total += order["amount"]`), đồng thời gán `steps = 1` lúc khởi tạo `total = 0` và giữ một dòng `steps += 1` trước lệnh `return`.

## 3. Số bước của count_big_orders: f(n, k) =

Với danh sách có n đơn, trong đó có k đơn lớn:
- Khởi tạo `count = 0`: chạy 1 lần.
- Dòng kiểm tra `if`: chạy n lần (đơn nào cũng phải kiểm tra điều kiện).
- Dòng `count += 1`: chạy k lần (chỉ chạy khi điều kiện đúng).
- Dòng `return count, steps`: chạy 1 lần.

Tổng số bước là `f(n, k) = n + k + 2`.

## 4. Số bước nhỏ nhất và lớn nhất với 1.000 đơn

| Trường hợp | Khi nào | Số bước |
|---|---|---|
| Nhỏ nhất | Không có đơn lớn nào (k = 0, cả 1.000 đơn đều nhỏ hơn ngưỡng) | 1002 |
| Lớn nhất | Tất cả 1.000 đơn đều là đơn lớn (k = 1000, đơn nào cũng từ ngưỡng trở lên) | 2002 |

## 5. Dòng điều kiện sai

Đơn đúng 500.000đ có được tính là đơn lớn vì yêu cầu là đơn có giá trị từ 500.000đ trở lên.

Dòng điều kiện bị sai là `if order["amount"] > threshold:` do dùng dấu `>` nên bỏ sót mất các đơn bằng đúng 500.000đ. Cần sửa lại thành `if order["amount"] >= threshold:`.

## 6. Rút gọn Big-O

Rút gọn theo quy tắc giữ lại bậc cao nhất và bỏ các hằng số:
- `O(n + 2)` rút gọn thành `O(n)`.
- `O(2n + 2)` rút gọn thành `O(n)`.

Hai hàm có số bước cụ thể khác nhau nhưng lại cùng Big-O là `O(n)` vì khi số lượng đơn n tăng lớn, số bước của cả hai hàm đều tăng tỉ lệ bậc nhất theo n. Các hệ số nhân (như 2) hay số cộng thêm (+ 2) không làm thay đổi tốc độ tăng trưởng tuyến tính đó.

## 7. Số bước khi tăng từ 1.000 lên 10.000 đơn

Với 1.000 đơn thì `total_revenue` chạy `1000 + 2 = 1002` bước, còn với 10.000 đơn thì chạy `10000 + 2 = 10002` bước. Tỉ lệ `10002 / 1002` xấp xỉ 9,98 nên số bước tăng khoảng 10 lần.
