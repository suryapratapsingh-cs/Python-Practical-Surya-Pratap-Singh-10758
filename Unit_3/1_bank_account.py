# Name: Surya Pratap Singh
# Roll No: RU_25-10758
# Unit: 3
# Question No: 3.1
# Title: Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 4.0         # class variable (% per year)
    MIN_BALANCE = 500           # overdraft protection limit

    def __init__(self, account_number, holder, opening_balance=0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 8 digits")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative")
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = opening_balance           # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ----- helpers -----
    def _log(self, kind, amount):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{stamp} | {kind:<12} | Rs.{amount:>10.2f} | Balance: Rs.{self.__balance:.2f}")

    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    # ----- operations -----
    def deposit(self, amount, kind="DEPOSIT"):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount
        self._log(kind, amount)

    def withdraw(self, amount, kind="WITHDRAW"):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self.__balance - amount < BankAccount.MIN_BALANCE:
            raise ValueError(f"Overdraft protection: minimum balance Rs.{BankAccount.MIN_BALANCE} must remain")
        self.__balance -= amount
        self._log(kind, amount)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account")
        self.withdraw(amount, "TRANSFER OUT")
        other.deposit(amount, "TRANSFER IN")

    def show(self):
        print(f"  Account No : {self._account_number}")
        print(f"  Holder     : {self.holder}")
        print(f"  Balance    : Rs.{self.__balance:.2f}")
        print("  Transactions:")
        for h in self.history:
            print("   ", h)

    @classmethod
    def set_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 8


accounts = {}


def get_account(prompt):
    number = input(prompt).strip()
    if number not in accounts:
        raise ValueError("Account not found")
    return accounts[number]


while True:
    print("\n===== BANKING APPLICATION =====")
    print("1. Create account      2. Deposit        3. Withdraw")
    print("4. Transfer            5. Show account   6. Update interest rate")
    print("7. Bank summary        0. Exit")
    ch = input("Enter choice: ").strip()
    try:
        if ch == "1":
            num = input("Enter 8-digit account number: ").strip()
            if num in accounts:
                raise ValueError("Account already exists")
            name = input("Enter holder name: ").strip()
            bal = float(input("Enter opening balance: "))
            accounts[num] = BankAccount(num, name, bal)
            print("  Account created successfully.")
        elif ch == "2":
            acc = get_account("Account number: ")
            acc.deposit(float(input("Amount: ")))
            print(f"  Done. New balance: Rs.{acc.get_balance():.2f}")
        elif ch == "3":
            acc = get_account("Account number: ")
            acc.withdraw(float(input("Amount: ")))
            print(f"  Done. New balance: Rs.{acc.get_balance():.2f}")
        elif ch == "4":
            src = get_account("From account number: ")
            dst = get_account("To account number: ")
            src.transfer(dst, float(input("Amount: ")))
            print("  Transfer successful.")
        elif ch == "5":
            get_account("Account number: ").show()
        elif ch == "6":
            BankAccount.set_interest_rate(float(input("New interest rate (%): ")))
            print(f"  Interest rate updated to {BankAccount.interest_rate}%")
        elif ch == "7":
            print(f"  Total accounts : {BankAccount.total_accounts}")
            print(f"  Interest rate  : {BankAccount.interest_rate}%")
        elif ch == "0":
            print("Thank you for banking with us!")
            break
        else:
            print("  Invalid choice!")
    except ValueError as e:
        print(f"  Error: {e}")
