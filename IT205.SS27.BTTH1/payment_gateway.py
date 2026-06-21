"""
payment_gateway.py
-------------------
Minh họa kỹ thuật Duck Typing: VNPayGateway và ViettelMoneyGateway là 2 lớp
HOÀN TOÀN ĐỘC LẬP, không kế thừa từ một interface/abstract chung nào cả.
Hàm process_payment() chỉ quan tâm đối tượng truyền vào có phương thức
execute_pay(account, amount) hay không -- "Nếu nó kêu như con vịt thì nó
là con vịt" (Duck Typing).
"""


class VNPayGateway:
    """Cổng thanh toán VNPay - độc lập, không kế thừa BaseAccount hay interface nào."""

    def execute_pay(self, account, amount):
        print(f"[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}...")
        account.withdraw(amount)
        return True


class ViettelMoneyGateway:
    """Cổng thanh toán Viettel Money - độc lập, không kế thừa BaseAccount hay interface nào."""

    def execute_pay(self, account, amount):
        print(f"[Hệ thống Viettel Money]: Đang kết nối tới tài khoản {account.account_number}...")
        account.withdraw(amount)
        return True


def process_payment(payment_gateway, account, amount):
    """
    Hàm toàn cục độc lập, KHÔNG quan tâm payment_gateway thuộc class nào.
    Miễn là đối tượng truyền vào có hàm execute_pay(account, amount) thì
    hàm này hoạt động được -- đây chính là tinh thần của Duck Typing, cho
    phép tích hợp hàng trăm cổng thanh toán mới trong tương lai mà không
    cần sửa code ở lớp tài khoản gốc hay ở hàm này.

    Bẫy 4: nếu đối tượng truyền vào không có execute_pay -> bắt AttributeError.
    """
    try:
        payment_gateway.execute_pay(account, amount)
        print("Xác thực thanh toán bằng Duck Typing thành công!")
        print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,.0f} VND.")
        print(f"Số dư mới: {account.balance:,.0f} VND.")
    except AttributeError:
        print("Cổng thanh toán không hợp lệ hoặc chưa được tích hợp")
