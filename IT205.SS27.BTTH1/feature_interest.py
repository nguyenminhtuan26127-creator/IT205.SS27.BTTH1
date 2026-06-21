"""
feature_interest.py
----------------------
Chức năng 4: Tích lũy / Áp dụng lãi suất định kỳ.

Chỉ áp dụng cho tài khoản có tính chất tiết kiệm (SavingsAccount hoặc
HybridAccount, vì HybridAccount kế thừa SavingsAccount). CreditAccount
không hỗ trợ tính năng này.
"""

from account_models import SavingsAccount, CreditAccount


def feature4_apply_interest(current_account):
    if current_account is None:
        print("\nHệ thống chưa có tài khoản nào được chọn. Vui lòng mở/chọn tài khoản trước.")
        return

    if isinstance(current_account, CreditAccount):
        print("\nTài khoản Tín dụng không hỗ trợ tính năng tích lũy lãi suất.")
        return

    if isinstance(current_account, SavingsAccount):
        print("\n--- TÍNH LÃI ĐỊNH KỲ ---")
        print(f"Số dư trước tính lãi: {current_account.balance:,.0f} VND")
        print(f"Lãi suất năm: {current_account.interest_rate * 100:.1f}%")
        interest = current_account.apply_interest()
        print(f"Tiền lãi nhận được: +{interest:,.0f} VND")
        print(f"Số dư mới sau khi cộng lãi: {current_account.balance:,.0f} VND")
    else:
        print("\nLoại tài khoản này không hỗ trợ tính năng lãi suất.")
