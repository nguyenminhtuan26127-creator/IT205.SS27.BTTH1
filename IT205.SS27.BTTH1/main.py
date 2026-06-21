"""
main.py
--------
Điểm khởi chạy chương trình Vietcombank Digibank Pro Simulator.
Chỉ chịu trách nhiệm hiển thị menu và điều phối (route) sang các module
feature_*.py tương ứng. Toàn bộ logic nghiệp vụ nằm trong các module riêng
để dễ quản lý, mở rộng và sửa lỗi độc lập.
"""

from feature_open_account import feature1_open_account
from feature_view_info import feature2_view_info
from feature_transaction import feature3_transaction
from feature_interest import feature4_apply_interest
from feature_compare_merge import feature5_compare_merge
from feature_payment import feature6_payment


def main():
    # State chung của toàn hệ thống, được truyền vào/lấy ra từ mỗi feature
    accounts = []          # Danh sách toàn bộ tài khoản đã mở trong hệ thống
    current_account = None  # Tài khoản đang được chọn để giao dịch

    while True:
        print("\n" + " VIETCOMBANK DIGIBANK PRO SIMULATOR ".center(70, "="))
        print('''
        1. Mở tài khoản mới (Chọn loại tài khoản)
        2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)
        3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)
        4. Tích lũy / Áp dụng lãi suất định kỳ
        5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)
        6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)
        7. Thoát chương trình
        ''')
        print("=" * 70)

        choice = input("Chọn chức năng (1-7): ").strip()

        match choice:
            case "1":
                new_account = feature1_open_account(accounts)
                if new_account is not None:
                    current_account = new_account

            case "2":
                feature2_view_info(current_account)

            case "3":
                feature3_transaction(current_account)

            case "4":
                feature4_apply_interest(current_account)

            case "5":
                feature5_compare_merge(accounts, current_account)

            case "6":
                feature6_payment(current_account)

            case "7":
                print("\nCảm ơn đã trải nghiệm hệ thống Vietcombank Digibank Pro Simulator!")
                break

            case _:
                print("\nChức năng không tồn tại!")


if __name__ == "__main__":
    main()
