"""
account_models.py
------------------
Module định nghĩa toàn bộ các lớp tài khoản của hệ thống Vietcombank Digibank
Pro Simulator: lớp trừu tượng BaseAccount, các lớp con SavingsAccount/
CreditAccount, lớp Mixin DigitalPremiumMixin và lớp đa kế thừa HybridAccount.
"""

from abc import ABC, abstractmethod


class BaseAccount(ABC):
    """
    Lớp trừu tượng (Abstract Base Class) làm bộ khung chuẩn cho mọi loại
    tài khoản trong hệ thống. Không thể khởi tạo trực tiếp lớp này vì có
    chứa @abstractmethod (Bẫy 1: Python tự ném TypeError nếu cố tình gọi
    BaseAccount(...) trực tiếp, đây là cơ chế bảo vệ tính trừu tượng có
    sẵn của ABCMeta).
    """

    # Class Attribute: dùng chung cho tất cả các đối tượng/lớp con
    bank_name = "Vietcombank"

    def __init__(self, account_number, owner_name, balance=0):
        self._account_number = account_number
        # Gọi qua property setter để tự động chuẩn hóa tên (in hoa, xóa khoảng trắng thừa)
        self.owner_name = owner_name
        # Private attribute (đóng gói số dư) -> tên thật sự là _BaseAccount__balance
        self.__balance = balance

    # ---------------------- PROPERTIES ----------------------
    @property
    def balance(self):
        """Chỉ cho đọc số dư, không cho ghi trực tiếp (không có setter)."""
        return self.__balance

    @property
    def account_number(self):
        return self._account_number

    @property
    def owner_name(self):
        return self._owner_name

    @owner_name.setter
    def owner_name(self, name):
        # Chuẩn hóa: xóa khoảng trắng thừa ở 2 đầu và giữa các từ, sau đó in hoa
        self._owner_name = " ".join(name.split()).upper()

    # ---------------------- PROTECTED HELPER ----------------------
    def _adjust_balance(self, delta):
        """
        Vì __balance bị name-mangling (chỉ BaseAccount truy cập trực tiếp được),
        các lớp con phải dùng phương thức bảo vệ (protected) này để cộng/trừ
        số dư một cách an toàn, vẫn giữ nguyên tính đóng gói (encapsulation).
        """
        self.__balance += delta

    # ---------------------- ABSTRACT METHODS ----------------------
    @abstractmethod
    def deposit(self, amount):
        """Mỗi loại tài khoản phải tự định nghĩa cách nạp tiền (Đa hình)."""
        raise NotImplementedError

    @abstractmethod
    def withdraw(self, amount):
        """Mỗi loại tài khoản phải tự định nghĩa cách rút tiền (Đa hình)."""
        raise NotImplementedError

    # ---------------------- OPERATOR OVERLOADING ----------------------
    def __add__(self, other):
        """
        Nạp chồng toán tử +: cộng số dư của 2 tài khoản bất kỳ.
        Bẫy 3: nếu `other` không phải là BaseAccount (ví dụ str, int) thì
        trả về NotImplemented để Python tự xử lý (sẽ ném TypeError chuẩn
        của Python thay vì lỗi logic mơ hồ).
        """
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance + other.balance

    def __lt__(self, other):
        """
        Nạp chồng toán tử <: so sánh số dư của 2 tài khoản.
        Bẫy 3: tương tự __add__, trả về NotImplemented nếu kiểu không hợp lệ.
        """
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance < other.balance

    # ---------------------- STATIC & CLASS METHOD ----------------------
    @staticmethod
    def validate_account_number(account_number):
        """
        Static method: không cần self/cls vì logic kiểm tra hoàn toàn độc lập
        với trạng thái của đối tượng/lớp. Kiểm tra số tài khoản phải là
        chuỗi gồm đúng 10 chữ số.
        """
        return isinstance(account_number, str) and account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_bank_name(cls, new_name):
        """
        Class method: dùng cls để thay đổi Class Attribute `bank_name`,
        áp dụng cho toàn bộ hệ thống (mọi đối tượng tạo sau và trước đó
        đều thấy tên ngân hàng mới, vì đây là thuộc tính chung của lớp).
        """
        cls.bank_name = new_name

    def __repr__(self):
        return f"{type(self).__name__}({self.account_number}, {self.owner_name}, {self.balance:,.0f} VND)"


class SavingsAccount(BaseAccount):
    """Tài khoản Tiết kiệm: có lãi suất, phạt 2% khi rút trước hạn."""

    def __init__(self, account_number, owner_name, balance=0, interest_rate=0.05):
        # super().__init__() tái sử dụng logic khởi tạo của lớp cha (kế thừa)
        super().__init__(account_number, owner_name, balance)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        """Ghi đè (override): nạp tiền bình thường, không có phụ phí."""
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0.")
        self._adjust_balance(amount)
        return amount

    def withdraw(self, amount):
        """
        Ghi đè (override): rút tiền trước hạn bị phạt 2% trên số tiền rút.
        Trả về tuple (amount, penalty) để lớp gọi (feature) hiển thị chi tiết.
        """
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0.")
        penalty = amount * 0.02
        total_deduct = amount + penalty
        if total_deduct > self.balance:
            raise ValueError("Số dư không đủ để thực hiện giao dịch (bao gồm phí phạt rút trước hạn).")
        self._adjust_balance(-total_deduct)
        return amount, penalty

    def apply_interest(self):
        """Tính lãi dựa trên số dư hiện tại và cộng trực tiếp vào tài khoản."""
        interest = self.balance * self.interest_rate
        self._adjust_balance(interest)
        return interest


class CreditAccount(BaseAccount):
    """Tài khoản Tín dụng: cho phép số dư âm trong phạm vi credit_limit."""

    def __init__(self, account_number, owner_name, balance=0, credit_limit=20_000_000):
        super().__init__(account_number, owner_name, balance)
        self.credit_limit = credit_limit

    def withdraw(self, amount):
        """
        Ghi đè (override): cho phép tiêu tiền ngay cả khi số dư về âm,
        miễn là balance - amount >= -credit_limit.
        Bẫy 2: nếu vượt hạn mức thấu chi -> từ chối giao dịch (ValueError).
        """
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0.")
        new_balance = self.balance - amount
        if new_balance < -self.credit_limit:
            raise ValueError("Vượt quá hạn mức thấu chi cho phép")
        self._adjust_balance(-amount)
        return amount

    def deposit(self, amount):
        """Ghi đè (override): nạp tiền vào tài khoản tín dụng = trả nợ (giảm nợ/tăng số dư)."""
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0.")
        self._adjust_balance(amount)
        return amount


class DigitalPremiumMixin:
    """
    Mixin Class: KHÔNG kế thừa từ BaseAccount, chỉ cung cấp thêm tính năng
    số cao cấp (hoàn tiền) cho bất kỳ lớp nào "trộn" (mix) nó vào, miễn là
    lớp đó có sẵn phương thức _adjust_balance (đến từ BaseAccount).
    """

    def cashback_reward(self, amount):
        """Hoàn tiền 1% cho giao dịch trực tuyến > 5,000,000 VND."""
        if amount > 5_000_000:
            cashback = amount * 0.01
            self._adjust_balance(cashback)
            return cashback
        return 0


class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    """
    Tài khoản Đa năng (Hybrid): Đa kế thừa (Multiple Inheritance) từ
    SavingsAccount (sinh lãi) và DigitalPremiumMixin (hoàn tiền cao cấp).

    MRO (Method Resolution Order) theo C3-linearization của Python:
        HybridAccount -> SavingsAccount -> BaseAccount -> ABC
                       -> DigitalPremiumMixin -> object
    Có thể kiểm tra trực tiếp bằng HybridAccount.__mro__ hoặc
    HybridAccount.mro().
    """
    # Không cần định nghĩa lại __init__/deposit/withdraw/apply_interest:
    # toàn bộ được kế thừa nguyên vẹn từ SavingsAccount theo đúng MRO.
    # cashback_reward() được kế thừa từ DigitalPremiumMixin.
    pass


if __name__ == "__main__":
    # Demo nhanh Bẫy 1: khởi tạo trực tiếp lớp trừu tượng BaseAccount
    try:
        acc = BaseAccount("0123456789", "test")
    except TypeError as e:
        print(f"[Bẫy 1 - OK] Không thể khởi tạo BaseAccount trực tiếp: {e}")

    print("MRO của HybridAccount:")
    for cls in HybridAccount.__mro__:
        print(" ->", cls.__name__)
