"""
feature_transaction.py
-------------------------
Chức năng 3: Giao dịch Nạp / Rút tiền & tính điểm thưởng (Đa hình).

Cùng một lệnh gọi current_account.deposit(amount) / current_account.withdraw(amount),
nhưng hành vi thực thi sẽ khác nhau tùy loại tài khoản đang active
(SavingsAccount phạt 2% khi rút, CreditAccount cho phép thấu chi, ...).
Đây chính là Đa hình (Polymorphism).
"""

from account_models import DigitalPremiumMixin
from utils import parse_money


def feature3_transaction(current_account):
    if current_account is None:
        print("\nHệ thống chưa có tài khoản nào được chọn. Vui lòng mở/chọn tài khoản trước.")
        return

    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")
    choice = input("Chọn giao dịch (1-2): ").strip()

    if choice == "1":
        _handle_deposit(current_account)
    elif choice == "2":
        _handle_withdraw(current_account)
    else:
        print("Lựa chọn không hợp lệ!")


def _handle_deposit(current_account):
    amount_text = input("Nhập số tiền nạp: ").strip()
    try:
        amount = parse_money(amount_text)
        # Đa hình: deposit() ở đây có thể là của SavingsAccount, CreditAccount hoặc HybridAccount
        current_account.deposit(amount)
        print("\nNạp tiền thành công!")

        # Nếu tài khoản có "trộn" DigitalPremiumMixin (ví dụ HybridAccount) thì
        # tự động kiểm tra điều kiện hoàn tiền cho giao dịch lớn (Duck-typing-like check
        # bằng isinstance trên Mixin, không liên quan đến BaseAccount).
        if isinstance(current_account, DigitalPremiumMixin):
            cashback = current_account.cashback_reward(amount)
            if cashback > 0:
                print(f"[Ưu đãi Premium]: Bạn được hoàn tiền 1% ({cashback:,.0f} VND) vào tài khoản!")

        print(f"Số dư mới: {current_account.balance:,.0f} VND")
    except ValueError as e:
        print(f"Giao dịch thất bại: {e}")


def _handle_withdraw(current_account):
    amount_text = input("Nhập số tiền cần rút: ").strip()
    try:
        amount = parse_money(amount_text)
        result = current_account.withdraw(amount)
        print("\nRút tiền thành công!")

        if isinstance(result, tuple):
            # Trường hợp SavingsAccount/HybridAccount: trả về (amount, penalty)
            _, penalty = result
            print(f"Số tiền rút: {amount:,.0f} VND")
            print(f"Phí phạt rút trước hạn (2%): {penalty:,.0f} VND")
            print(f"Số dư còn lại: {current_account.balance:,.0f} VND")
        else:
            # Trường hợp CreditAccount: cho phép số dư âm trong hạn mức
            if current_account.balance < 0:
                print("(Đã sử dụng hạn mức thấu chi)")
            print(f"Số tiền rút: {amount:,.0f} VND")
            print(f"Số dư hiện tại: {current_account.balance:,.0f} VND")
    except ValueError as e:
        print(f"Giao dịch thất bại: {e}")
