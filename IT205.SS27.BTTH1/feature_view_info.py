"""
feature_view_info.py
----------------------
Chức năng 2: Xem thông tin chi tiết tài khoản hiện tại & in danh sách MRO
của lớp đó (kiểm tra kỹ thuật đa kế thừa).
"""


def feature2_view_info(current_account):
    if current_account is None:
        print("\nHệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")
    print(f"Loại tài khoản: {type(current_account).__name__}")
    print(f"Ngân hàng: {current_account.bank_name}")
    print(f"Số tài khoản: {current_account.account_number}")
    print(f"Chủ tài khoản: {current_account.owner_name}")
    print(f"Số dư: {current_account.balance:,.0f} VND")

    # Hiển thị thuộc tính riêng tùy loại tài khoản (đa hình về thuộc tính)
    if hasattr(current_account, "interest_rate"):
        print(f"Lãi suất: {current_account.interest_rate * 100:.1f}% / năm")
    if hasattr(current_account, "credit_limit"):
        print(f"Hạn mức tín dụng: {current_account.credit_limit:,.0f} VND")

    print("\n--- KIỂM TRA MRO (Method Resolution Order) ---")
    mro_chain = " -> ".join(cls.__name__ for cls in type(current_account).__mro__)
    print(mro_chain)
