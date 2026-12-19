# Name: Your Name | Roll No: 001 | Unit: 3 | Question: 3.1
# Multi-Account Banking Application


class BankAccount:
    total_accounts = 0           # class variable
    interest_rate = 4.0          # class variable (percent)
    OVERDRAFT_LIMIT = 500.0      # class variable

    def __init__(self, owner, initial_deposit=0.0):
        self.owner = owner
        BankAccount.total_accounts += 1
        self._account_number = str(100000 + BankAccount.total_accounts)  # protected
        self.__balance = float(initial_deposit)                          # private
        self._transactions = [f"OPENING: +{initial_deposit:.2f}"]

    # ---------- Properties ----------
    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    # ---------- Core operations ----------
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return False
        self.__balance += amount
        self._transactions.append(f"DEPOSIT: +{amount:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive.")
            return False
        if self.__balance - amount < -BankAccount.OVERDRAFT_LIMIT:
            print("Overdraft limit exceeded. Transaction denied.")
            return False
        self.__balance -= amount
        self._transactions.append(f"WITHDRAW: -{amount:.2f}")
        return True

    def transfer(self, target, amount):
        if self.withdraw(amount):
            target.deposit(amount)
            self._transactions.append(f"TRANSFER to {target.account_number}: -{amount:.2f}")
            target._transactions.append(f"TRANSFER from {self.account_number}: +{amount:.2f}")
            return True
        return False

    def apply_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        if interest > 0:
            self.deposit(interest)

    def show_history(self):
        print(f"\nHistory for {self.owner} ({self._account_number}):")
        for t in self._transactions:
            print("  ", t)
        print(f"Balance: {self.__balance:.2f}")

    # ---------- Class & static methods ----------
    @classmethod
    def set_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(acc_no):
        return isinstance(acc_no, str) and len(acc_no) == 6 and acc_no.isdigit()


def find_account(accounts, acc_no):
    if not BankAccount.validate_account_number(acc_no):
        print("Invalid account number format.")
        return None
    if acc_no not in accounts:
        print("Account not found.")
        return None
    return accounts[acc_no]


def main():
    accounts = {}   # account_number -> BankAccount
    while True:
        print("\n===== BANKING MENU =====")
        print("1. Open account      2. Deposit        3. Withdraw")
        print("4. Transfer          5. Show history   6. Apply interest")
        print("7. Change interest rate (class method)  8. Total accounts")
        print("0. Exit")
        choice = input("Choice: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            name = input("Owner name: ")
            amt = float(input("Initial deposit: "))
            acc = BankAccount(name, amt)
            accounts[acc.account_number] = acc
            print("Account created. Number:", acc.account_number)
        elif choice in {"2", "3", "5", "6"}:
            acc = find_account(accounts, input("Account number: "))
            if not acc:
                continue
            if choice == "2":
                acc.deposit(float(input("Amount: ")))
            elif choice == "3":
                acc.withdraw(float(input("Amount: ")))
            elif choice == "5":
                acc.show_history()
            elif choice == "6":
                acc.apply_interest()
            print("Balance:", acc.get_balance())
        elif choice == "4":
            src = find_account(accounts, input("From account: "))
            dst = find_account(accounts, input("To account: "))
            if src and dst:
                amt = float(input("Amount: "))
                if src.transfer(dst, amt):
                    print("Transfer successful.")
        elif choice == "7":
            BankAccount.set_interest_rate(float(input("New rate (%): ")))
            print("Interest rate updated to", BankAccount.interest_rate, "%")
        elif choice == "8":
            print("Total accounts:", BankAccount.total_accounts)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
    