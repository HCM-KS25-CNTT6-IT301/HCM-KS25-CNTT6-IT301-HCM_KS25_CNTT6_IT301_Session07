"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity."""

import re

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Trả về bản sao danh sách mẫu."""
    return [order[:] for order in SAMPLE]


def money(amount):
    """Đổi số tiền sang dạng có dấu chấm phân cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".") + "đ"


def _normalize_code(code):
    """Kiểm tra và chuẩn hóa mã đơn."""
    if not isinstance(code, str):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    normalized = code.strip().upper()
    if re.fullmatch(r"PC[0-9]{4}", normalized) is None:
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    return normalized


def add_order(orders, code, amount_text):
    """Thêm đơn mới vào cuối danh sách."""
    normalized_code = _normalize_code(code)
    if isinstance(amount_text, bool):
        raise ValueError("Số tiền phải là số nguyên dương")
    amount_string = str(amount_text).strip()
    if re.fullmatch(r"[0-9]+", amount_string) is None:
        raise ValueError("Số tiền phải là số nguyên dương")
    amount = int(amount_string)
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    order = [normalized_code, "MOI", amount]
    orders.append(order)
    return order


def cancel_order(orders, code):
    """Hủy mọi đơn đang chờ có mã tương ứng."""
    normalized_code = _normalize_code(code)
    cancelled = 0
    for order in orders:
        if order[0] == normalized_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled += 1
    if cancelled == 0:
        raise ValueError(f"Không có đơn {normalized_code} đang chờ")
    return cancelled


def compact(orders):
    """Dồn đơn MOI lên đầu, giữ thứ tự MOI và đếm số phép gán vào list."""
    write_index = 0
    assignments = 0
    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            if write_index != read_index:
                # Đổi chỗ để đơn HUY bị đẩy ra sau mà không đổi thứ tự MOI.
                orders[write_index], orders[read_index] = (
                    orders[read_index],
                    orders[write_index],
                )
                assignments += 2
            write_index += 1
    return write_index, assignments


def drop_cancelled(orders):
    """Dồn đơn MOI lên đầu rồi cắt phần đuôi một lần."""
    write_index = 0
    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            if write_index != read_index:
                orders[write_index] = orders[read_index]
            write_index += 1
    removed = len(orders) - write_index
    del orders[write_index:]
    return removed


def merge_duplicates(orders):
    """Gộp những đơn cùng mã đứng liền nhau, giữ đơn đầu mỗi nhóm."""
    if not orders:
        return 0

    write_index = 1
    for read_index in range(1, len(orders)):
        if orders[read_index][0] != orders[write_index - 1][0]:
            if write_index != read_index:
                orders[write_index] = orders[read_index]
            write_index += 1
    removed = len(orders) - write_index
    del orders[write_index:]
    return removed


def reverse_in_place(orders):
    """Đảo thứ tự tại chỗ bằng hai chỉ số."""
    left_index = 0
    right_index = len(orders) - 1
    while left_index < right_index:
        orders[left_index], orders[right_index] = (
            orders[right_index],
            orders[left_index],
        )
        left_index += 1
        right_index -= 1
