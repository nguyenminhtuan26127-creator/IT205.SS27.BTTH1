"""
feature_compare_merge.py
---------------------------
Chức năng 5: Kiểm tra tính năng gộp tài khoản & so sánh (Operator Overloading).

Sử dụng __lt__ (so sánh số dư bằng toán tử <) và __add__ (gộp số dư bằng
toán tử +) đã được nạp chồng trong BaseAccount.
"""


def feature5_compare_merge(accounts, current_account):
    if current_account is None:
        print("\nVui lòng mở/chọn tài khoản hiện tại trước (Chức năng 1).")
        return

    others = [acc for acc in accounts if acc is not current_account]
    if not others:
        print("\nHệ thống chưa có tài khoản khác để so sánh/gộp số dư.")
        return

    print("\n--- ĐỒNG BỘ & SO SÁNH TÀI KHOẢN (OPERATOR OVERLOADING) ---")
    print(f"Tài khoản hiện tại (A): {current_account.owner_name} (Số dư: {current_account.balance:,.0f} VND)")
    print("Danh sách tài khoản khác trong hệ thống:")
    for idx, acc in enumerate(others, start=1):
        print(f"{idx}. {acc.account_number} - {acc.owner_name} (Số dư: {acc.balance:,.0f} VND)")

    choice = input("Chọn tài khoản đối ứng (B) theo số thứ tự: ").strip()
    try:
        target = others[int(choice) - 1]
    except (ValueError, IndexError):
        print("Lựa chọn không hợp lệ!")
        return

    print(f"Tài khoản đối ứng (B): {target.owner_name} (Số dư: {target.balance:,.0f} VND)")

    # --- Toán tử __lt__ (Bẫy 3: nếu kiểu không hợp lệ, Python sẽ tự ném TypeError
    # vì __lt__ trả về NotImplemented khi không phải BaseAccount) ---
    try:
        if current_account < target:
            print("[Kết quả So sánh (__lt__)]: Số dư tài khoản A NHỎ HƠN số dư tài khoản B.")
        else:
            print("[Kết quả So sánh (__lt__)]: Số dư tài khoản A LỚN HƠN HOẶC BẰNG số dư tài khoản B.")
    except TypeError:
        print("[Kết quả So sánh (__lt__)]: Không thể so sánh (kiểu dữ liệu không hợp lệ).")

    # --- Toán tử __add__ ---
    try:
        total = current_account + target
        print(f"[Kết quả Tổng hợp (__add__)]: Tổng số tiền sở hữu của cả 2 tài khoản là: {total:,.0f} VND.")
    except TypeError:
        print("[Kết quả Tổng hợp (__add__)]: Không thể cộng (kiểu dữ liệu không hợp lệ).")
