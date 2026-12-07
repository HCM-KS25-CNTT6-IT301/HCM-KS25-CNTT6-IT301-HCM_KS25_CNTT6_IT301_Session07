# Phân tích Pharmacity Order Cleanup CLI

## Input và output

| Chức năng | Input | Kết quả | Trường hợp sai |
|---|---|---|---|
| Xem đơn | Không | In từng đơn, tiền có dấu chấm và tổng; danh sách rỗng in `Chưa có đơn nào.` | Không có |
| Nhận đơn | Mã `PC` + 4 chữ số, số tiền | Thêm `[mã, "MOI", tiền]`, báo `Đã nhận đơn <MÃ>.` | Mã sai: `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`; tiền không phải số nguyên dương: `Lỗi: Số tiền phải là số nguyên dương` |
| Hủy đơn | Mã đơn | Chuyển tất cả đơn cùng mã đang `MOI` thành `HUY`; báo số đơn | Không có đơn đang chờ: `Lỗi: Không có đơn <MÃ> đang chờ` |
| Bỏ đơn hủy | Chọn `1` trong menu dọn | Báo số đơn bỏ và số còn lại; giữ thứ tự đơn `MOI` | Danh sách rỗng hoặc không có đơn hủy thì số bỏ là 0 |
| Gộp trùng | Chọn `2` | Chỉ giữ đơn đầu của các nhóm mã giống nhau đứng liền nhau | Danh sách rỗng, một đơn, hoặc `A, B, A` đều xử lý không lỗi; `A, B, A` không gộp |
| Đảo thứ tự | Chọn `3` | Đảo danh sách tại chỗ | Danh sách rỗng hoặc một đơn không đổi |
| Thoát | Chọn `5` | `Đã chốt danh sách đơn. Tạm biệt!` | Menu chính/phụ sai in thông báo không hợp lệ rồi tiếp tục |

Mã đơn được bỏ khoảng trắng đầu/cuối và đổi thành chữ hoa trước khi dùng. Số tiền phải gồm chữ số ASCII và có giá trị lớn hơn 0.

## Luồng chương trình

1. Tạo bản sao của 9 đơn mẫu.
2. Hiện menu chính trong vòng lặp.
3. Xem, nhận hoặc hủy đơn theo lựa chọn; lỗi dữ liệu được in ra và vòng lặp tiếp tục.
4. Chức năng dọn mở menu phụ để bỏ đơn hủy, gộp đơn liền nhau, hoặc đảo thứ tự.
5. Chỉ kết thúc vòng lặp khi chọn `5`.

## Chạy tay `compact` trên danh sách mẫu

Chỉ số bắt đầu từ 0. `R` là chỉ số đọc, `W` là vị trí kế tiếp để ghi đơn `MOI`. Khi gặp một đơn `MOI` phía sau đơn `HUY`, đổi chỗ hai đơn; mỗi lần đổi chỗ tính hai phép gán phần tử vào list. Không tính phép đọc hay cập nhật biến chỉ số là phép gán vào list.

| Bước | R | W trước | Đơn đọc | Thao tác | List sau bước (mã-trạng thái) | Gán list |
|---:|---:|---:|---|---|---|---:|
| Bắt đầu | - | 0 | - | - | `1001-M, 1002-H, 1003-M, 1003-M, 1004-H, 1005-M, 1005-M, 1005-M, 1006-M` | 0 |
| 1 | 0 | 0 | 1001-M | Đã ở đúng vị trí | `1001-M, 1002-H, 1003-M, 1003-M, 1004-H, 1005-M, 1005-M, 1005-M, 1006-M` | 0 |
| 2 | 1 | 1 | 1002-H | Bỏ qua | `1001-M, 1002-H, 1003-M, 1003-M, 1004-H, 1005-M, 1005-M, 1005-M, 1006-M` | 0 |
| 3 | 2 | 1 | 1003-M | Đổi chỗ vị trí 1 và 2 | `1001-M, 1003-M, 1002-H, 1003-M, 1004-H, 1005-M, 1005-M, 1005-M, 1006-M` | 2 |
| 4 | 3 | 2 | 1003-M | Đổi chỗ vị trí 2 và 3 | `1001-M, 1003-M, 1003-M, 1002-H, 1004-H, 1005-M, 1005-M, 1005-M, 1006-M` | 2 |
| 5 | 4 | 3 | 1004-H | Bỏ qua | `1001-M, 1003-M, 1003-M, 1002-H, 1004-H, 1005-M, 1005-M, 1005-M, 1006-M` | 0 |
| 6 | 5 | 3 | 1005-M | Đổi chỗ vị trí 3 và 5 | `1001-M, 1003-M, 1003-M, 1005-M, 1004-H, 1002-H, 1005-M, 1005-M, 1006-M` | 2 |
| 7 | 6 | 4 | 1005-M | Đổi chỗ vị trí 4 và 6 | `1001-M, 1003-M, 1003-M, 1005-M, 1005-M, 1002-H, 1004-H, 1005-M, 1006-M` | 2 |
| 8 | 7 | 5 | 1005-M | Đổi chỗ vị trí 5 và 7 | `1001-M, 1003-M, 1003-M, 1005-M, 1005-M, 1005-M, 1004-H, 1002-H, 1006-M` | 2 |
| 9 | 8 | 6 | 1006-M | Đổi chỗ vị trí 6 và 8 | `1001-M, 1003-M, 1003-M, 1005-M, 1005-M, 1005-M, 1006-M, 1002-H, 1004-H` | 2 |

Kết quả: 7 đơn `MOI` ở đầu, hai đơn `HUY` ở cuối và **12 phép gán vào list** (6 lần đổi chỗ, mỗi lần 2 phần tử).

## Vì sao dùng dồn tại chỗ

Nếu gọi `remove` cho từng đơn hủy trong vòng lặp, mỗi lần xóa phải dịch các phần tử phía sau. Với `n` đơn, trường hợp xấu nhất có thể dịch tổng cộng `1 + 2 + ... + (n-1)`, tức `O(n²)` phần tử. Dồn bằng hai chỉ số đọc/ghi xem mỗi đơn một lần, sau đó xóa đuôi một lần; tổng thời gian `O(n)`, bộ nhớ phụ `O(1)`. `merge_duplicates` cũng dùng chỉ số đọc/ghi, thời gian `O(n)`.

Lệnh `del orders[write_index:]` chỉ thực hiện một lần sau lượt duyệt, không lặp thao tác dịch/xóa cho từng đơn; nó cắt phần đuôi không còn dùng và giữ nguyên list ban đầu. Vì thế cách này đáp ứng yêu cầu dọn tại chỗ, một lượt.

Đảo thứ tự dùng hai chỉ số từ hai đầu vào giữa; mỗi vòng đổi hai phần tử. Thời gian `O(n)`, bộ nhớ phụ `O(1)`.
