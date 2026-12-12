
class BankAccount:

    # Constructor
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    # Getter
    @property
    def balance(self):
        return self._balance

    # Setter
    @balance.setter
    def balance(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("موجودی باید عدد باشد")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = value

    # Deposit method
    def deposit(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError("مبلغ واریز باید عدد باشد")

        if amount <= 0:
            raise ValueError("مبلغ واریز باید مثبت باشد")

        self.balance = self.balance + amount
        print("واریز با موفقیت انجام شد.")

    # Withdraw method
    def withdraw(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError("مبلغ برداشت باید عدد باشد")

        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount
        print("برداشت با موفقیت انجام شد.")

    # Show account information
    def show_info(self):
        print("نام صاحب حساب:", self.owner)
        print("موجودی حساب:", self.balance)


# Creating an account
account = BankAccount("Ali", 5000)

# Initial balance
print("موجودی اولیه:")
print(account.balance)

# Deposit
print("\nواریز:")
account.deposit(2000)
print("موجودی جدید:", account.balance)

# Withdraw
print("\nبرداشت:")
account.withdraw(1000)
print("موجودی جدید:", account.balance)

# Account information
print("\nاطلاعات حساب:")
account.show_info()

# Testing negative balance
print("\nآزمایش موجودی منفی:")
try:
    account.balance = -500
except ValueError as error:
    print("خطا:", error)

# Testing insufficient balance
print("\nآزمایش برداشت بیش از موجودی:")
try:
    account.withdraw(10000)
except ValueError as error:
    print("خطا:", error)

# Testing zero deposit
print("\nآزمایش واریز صفر:")
try:
    account.deposit(0)
except ValueError as error:
    print("خطا:", error)
