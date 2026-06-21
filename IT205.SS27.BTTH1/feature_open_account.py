"""
feature_open_account.py
-------------------------
Chức năng 1: Mở tài khoản mới (chọn loại tài khoản: Tiết kiệm / Tín dụng / Hybrid).
"""

from account_models import BaseAccount, SavingsAccount, CreditAccount, HybridAccount
from utils import parse_money


def feature1_open_account(accounts):
    """
    Tạo và thêm một tài khoản mới vào danh sách `accounts`.
    Trả về đối tượng tài khoản mới (để main.py gán làm current_account),
    hoặc None nếu mở tài khoản thất bại (dữ liệu không hợp lệ).
    """
    print("\n--- CHỌN LOẠI TÀI KHOẢN ---")
    print("1. Savings Account (Tài khoản Tiết kiệm)")
    print("2. Credit Account (Tài khoản Tín dụng)")
    print("3. Hybrid Account (Tài khoản Đa năng)")
    acc_type = input("Chọn loại tài khoản (1-3): ").strip()

    if acc_type not in ("1", "2", "3"):
        print("\nLoại tài khoản không hợp lệ!")
        return None

    account_number = input("Nhập số tài khoản 10 chữ số: ").strip()
    # Bẫy: số tài khoản phải đúng 10 chữ số -> dùng @staticmethod của BaseAccount
    if not BaseAccount.validate_account_number(account_number):
        print("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
        return None

    if any(acc.account_number == account_number for acc in accounts):
        print("Số tài khoản đã tồn tại trong hệ thống!")
        return None

    owner_name_raw = input("Nhập tên chủ tài khoản: ")

    try:
        if acc_type == "1":
            interest_rate = float(input("Nhập lãi suất năm (ví dụ 0.05): ").strip())
            new_account = SavingsAccount(account_number, owner_name_raw, balance=0, interest_rate=interest_rate)
            print("\nMở tài khoản Tiết kiệm thành công!")

        elif acc_type == "2":
            limit_text = input("Nhập hạn mức tín dụng (ví dụ 20,000,000): ").strip()
            credit_limit = parse_money(limit_text)
            new_account = CreditAccount(account_number, owner_name_raw, balance=0, credit_limit=credit_limit)
            print("\nMở tài khoản Tín dụng thành công!")

        else:  # acc_type == "3"
            interest_rate = float(input("Nhập lãi suất năm (ví dụ 0.05): ").strip())
            new_account = HybridAccount(account_number, owner_name_raw, balance=0, interest_rate=interest_rate)
            print("\nMở tài khoản Đa năng (Hybrid) thành công!")

    except ValueError:
        print("Dữ liệu nhập không hợp lệ (lãi suất/hạn mức phải là số)!")
        return None

    accounts.append(new_account)
    print(f"Chủ tài khoản: {new_account.owner_name}")
    return new_account
