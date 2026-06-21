"""
feature_payment.py
---------------------
Chức năng 6: Thanh toán hóa đơn qua cổng trung gian (Duck Typing).
"""

from payment_gateway import VNPayGateway, ViettelMoneyGateway, process_payment
from utils import parse_money


def feature6_payment(current_account):
    if current_account is None:
        print("\nVui lòng mở/chọn tài khoản trước khi thanh toán.")
        return

    print("\n--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---")
    print("1. Thanh toán qua VNPay")
    print("2. Thanh toán qua Viettel Money")
    choice = input("Chọn cổng thanh toán (1-2): ").strip()

    if choice == "1":
        gateway = VNPayGateway()
    elif choice == "2":
        gateway = ViettelMoneyGateway()
    else:
        print("Cổng thanh toán không hợp lệ!")
        return

    amount_text = input("Nhập số tiền hóa đơn: ").strip()
    try:
        amount = parse_money(amount_text)
    except ValueError:
        print("Số tiền không hợp lệ!")
        return

    try:
        # process_payment không quan tâm `gateway` thuộc class nào (Duck Typing),
        # miễn là nó có execute_pay(account, amount). Bẫy 4 (AttributeError)
        # được xử lý bên trong process_payment().
        process_payment(gateway, current_account, amount)
    except ValueError as e:
        # Trường hợp account.withdraw() bên trong execute_pay() báo lỗi nghiệp vụ
        # (ví dụ vượt hạn mức / không đủ số dư)
        print(f"Thanh toán thất bại: {e}")
