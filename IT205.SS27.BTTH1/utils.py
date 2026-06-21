"""
utils.py
---------
Các hàm tiện ích dùng chung cho toàn hệ thống.
"""


def parse_money(text):
    """
    Chuyển chuỗi tiền tệ dạng người dùng nhập (ví dụ '1,000,000') thành số
    nguyên (int). Cho phép người dùng nhập có hoặc không có dấu phẩy.
    Ném ValueError nếu chuỗi không hợp lệ.
    """
    cleaned = text.replace(",", "").replace(".", "").strip()
    if not cleaned.isdigit():
        raise ValueError("Số tiền không hợp lệ, vui lòng chỉ nhập số.")
    return int(cleaned)


def format_money(amount):
    """Định dạng số tiền có dấu phẩy phân cách hàng nghìn, kèm đơn vị VND."""
    return f"{amount:,.0f} VND"
