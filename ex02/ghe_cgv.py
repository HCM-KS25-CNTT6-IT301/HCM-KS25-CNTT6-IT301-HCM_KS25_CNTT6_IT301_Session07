"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV."""

import re

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Tạo phòng trống, mỗi hàng là một list riêng."""
    if (type(rows) is not int or type(cols) is not int
            or not 1 <= rows <= 26 or not 1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")
    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    """Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Trả về sơ đồ ghế dạng nhiều dòng."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi tên ghế sang chỉ số hàng và ghế, tính từ 0."""
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")
    match = re.fullmatch(r"\s*([A-Za-z])([0-9]+)\s*", text)
    if match is None:
        raise ValueError("Ghế không hợp lệ")

    row_index = ord(match.group(1).upper()) - ord("A")
    seat_number = int(match.group(2))
    if not 0 <= row_index < len(hall) or not 1 <= seat_number <= len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")
    return row_index, seat_number - 1


def _seat_name(row_index, seat_index):
    """Đổi chỉ số ghế sang tên chuẩn."""
    return f"{chr(65 + row_index)}{seat_index + 1}"


def book(hall, text):
    """Đặt ghế và trả về tên ghế chuẩn."""
    row_index, seat_index = parse_seat(hall, text)
    seat_name = _seat_name(row_index, seat_index)
    if hall[row_index][seat_index] == "X":
        raise ValueError(f"Ghế {seat_name} đã có người đặt")
    hall[row_index][seat_index] = "X"
    return seat_name


def cancel(hall, text):
    """Hủy ghế và trả về tên ghế chuẩn."""
    row_index, seat_index = parse_seat(hall, text)
    seat_name = _seat_name(row_index, seat_index)
    if hall[row_index][seat_index] == ".":
        raise ValueError(f"Ghế {seat_name} chưa được đặt")
    hall[row_index][seat_index] = "."
    return seat_name


def free_count(hall):
    """Trả về (số ghế trống, tổng số ghế)."""
    total = sum(len(row) for row in hall)
    free = sum(seat == "." for row in hall for seat in row)
    return free, total


def find_block(hall, k):
    """Tìm khối k ghế trống đầu tiên, trả về tên ghế đầu và cuối."""
    if type(k) is not int or k < 1:
        return None

    for row_index, row in enumerate(hall):
        run_start = None
        run_length = 0
        for seat_index, seat in enumerate(row):
            if seat == ".":
                if run_start is None:
                    run_start = seat_index
                run_length += 1
                if run_length == k:
                    return (
                        _seat_name(row_index, run_start),
                        _seat_name(row_index, seat_index),
                    )
            else:
                run_start = None
                run_length = 0
    return None
