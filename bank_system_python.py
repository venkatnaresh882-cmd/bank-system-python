import random

class Bank:
    bname = "SBI"
    loc = "HYD"
    IFSC = "SBIN000806"
    timings = "9am-4pm"

    def __init__(self, name, phn, acno, actype, bal):
        self.name = name
        self.phn = phn
        self.acno = acno
        self.actype = actype
        self.bal = bal
        self.status = False

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def sub(a, b):
        return a - b

    # ---------------- LOGIN ----------------
    def login(self):
        attempts = 3
        while attempts > 0:
            ac = int(input("Enter account number: "))
            if ac == self.acno:
                otp = random.randint(1000, 9999)
                print(f"OTP sent to registered number {self.phn}")
                print(f"[Demo OTP: {otp}]")  # remove in real app

                user_otp = int(input("Enter OTP: "))
                if user_otp == otp:
                    print("\nLogin successful")
                    self.status = True
                    self.menu()
                    return
                else:
                    print("Invalid OTP")
            else:
                print("Invalid account number")

            attempts -= 1

        print("Account locked due to multiple failed attempts")

    # ---------------- MENU ----------------
    def menu(self):
        while self.status:
            print("\n----- SBI BANK MENU -----")
            print("1. Display Details")
            print("2. Check Balance")
            print("3. Deposit")
            print("4. Withdraw")
            print("5. Change Account Type")
            print("6. Logout")

            choice = input("Enter your choice: ")

            if choice == '1':
                self.display()
            elif choice == '2':
                self.check_balance()
            elif choice == '3':
                self.deposit()
            elif choice == '4':
                self.withdraw()
            elif choice == '5':
                self.change_account_type()
            elif choice == '6':
                print("Logged out successfully")
                self.status = False
            else:
                print("Invalid choice")

    # ---------------- FUNCTIONS ----------------
    def display(self):
        print(f"\nName: {self.name}")
        print(f"Phone: {self.phn}")
        print(f"Account No: {self.acno}")
        print(f"Account Type: {self.actype}")
        print(f"Balance: {self.bal}")

    def check_balance(self):
        print(f"Available balance: {self.bal}")

    def deposit(self):
        amount = int(input("Enter deposit amount: "))
        if amount > 0:
            self.bal = Bank.add(self.bal, amount)
            print(f"Deposited {amount}. New balance: {self.bal}")
        else:
            print("Enter valid amount")

    def withdraw(self):
        amount = int(input("Enter withdraw amount: "))
        if 0 < amount <= self.bal:
            self.bal = Bank.sub(self.bal, amount)
            print(f"Withdrawn {amount}. New balance: {self.bal}")
        else:
            print("Insufficient balance or invalid amount")

    def change_account_type(self):
        new_type = input("Enter new account type: ")
        self.actype = new_type
        print(f"Account type updated to {self.actype}")


# ---------------- USERS ----------------
c1 = Bank("naresh", 9392516812, 22690566303, "savings", 500)
c2 = Bank("srinivas", 7032985767, 207712432581, "savings", 800)
c3 = Bank("ramesh", 7036005767, 207712439021, "savings", 600)

customers = {
    c1.acno: c1,
    c2.acno: c2,
    c3.acno: c3
}


# ---------------- MAIN SYSTEM ----------------
def bank_system():
    print("\n-------- Welcome to SBI Bank --------\n")

    while True:
        try:
            ac_no = int(input("Enter account number (or 0 to exit): "))

            if ac_no == 0:
                print("Thank you for using SBI Bank")
                break

            if ac_no in customers:
                print(f"Welcome {customers[ac_no].name}, please login")
                customers[ac_no].login()
            else:
                print("Invalid account number")

        except ValueError:
            print("Please enter valid input")


bank_system()
