# Phân tích CGV Seat Map CLI

## Input và output

| Chức năng | Input | Output thường | Trường hợp lỗi |
|---|---|---|---|
| Tạo phòng | Số hàng, số ghế mỗi hàng | Phòng chỉ có ghế `"."`, các hàng độc lập | Kích thước sai kiểu hoặc ngoài giới hạn: `ValueError("Kích thước phòng không hợp lệ")` |
| Xem sơ đồ | Phòng hiện tại | Sơ đồ và `Còn trống <a>/<n> ghế` | Không có input |
| Đặt ghế | Tên ghế, ví dụ `C5` | `Đã đặt ghế C5.` | Sai cú pháp: `Lỗi: Ghế không hợp lệ`; ngoài phòng: `Lỗi: Ghế ngoài phòng chiếu`; đã đặt: `Lỗi: Ghế C5 đã có người đặt` |
| Hủy ghế | Tên ghế | `Đã hủy ghế C5.` | Cùng lỗi tên ghế như trên; ghế trống: `Lỗi: Ghế C5 chưa được đặt` |
| Tìm nhóm | Số người từ 1 đến 10 | Gợi ý khối trống đầu tiên hoặc `Không còn đủ ghế liền nhau.` | Không phải số nguyên hoặc ngoài 1–10: `Lỗi: Số người phải là số nguyên từ 1 đến 10` |
| Thoát | Chọn `5` | `Chúc quý khách xem phim vui vẻ!` | Lựa chọn khác 1–5: in thông báo lựa chọn không hợp lệ và hiện lại menu |

Tên ghế được bỏ khoảng trắng đầu/cuối và đổi thành chữ hoa. Sai cú pháp gồm `5B`, `CC5`, chuỗi rỗng; tên có cú pháp đúng nhưng không có trong phòng gồm `F1`, `A11`, `A0`.

## Luồng chương trình

1. Tạo phòng mẫu 5 hàng × 10 ghế rồi đặt sáu ghế có sẵn.
2. Lặp lại menu đến khi chọn thoát.
3. Với lựa chọn 1, vẽ sơ đồ và đếm ghế trống.
4. Với lựa chọn 2 hoặc 3, gọi hàm nghiệp vụ; nếu dữ liệu sai thì in lỗi và tiếp tục vòng lặp.
5. Với lựa chọn 4, kiểm tra số người; duyệt từng hàng từ A và từ trái sang phải để tìm khối đầu tiên.

## Tham chiếu list hai chiều

Cách nhân list làm hai hàng cùng tham chiếu một list:

```text
hall = [["."] * 3] * 2
hall ──> [ ──┬──> [".", ".", "."]
             └──> [".", ".", "."]  (cùng một list)
hall[0] is hall[1]  # True
```

Tạo từng hàng riêng bằng list comprehension:

```text
hall = [["."] * 3 for _ in range(2)]
hall ──> [ ───────> [".", ".", "."]
          └───────> [".", ".", "."]  (hai list riêng)
hall[0] is hall[1]  # False
```

Do đó đổi `hall[0][1]` chỉ thay đổi hàng đầu, không ảnh hưởng hàng sau.

## Đổi tên ghế và độ phức tạp

Với `C5`: chỉ số hàng là `ord("C") - ord("A") = 2`; chỉ số ghế là `5 - 1 = 4`. Vì vậy truy cập là `hall[2][4]`.

Gọi `R` là số hàng, `C` là số ghế mỗi hàng:

- Đặt/hủy: `O(1)` để truy cập và đổi ô sau khi đọc tên ghế.
- Đếm ghế trống: `O(R × C)` vì cần xem từng ô.
- Tìm khối: xấu nhất `O(R × C)`. Mỗi hàng được duyệt một lượt, khối không nối qua hai hàng.
