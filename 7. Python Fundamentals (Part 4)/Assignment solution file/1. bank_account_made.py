class Bank:
    def __init__(self, account_number, owner_name, balance):
        self.account_number = account_number
        self.owner_name = owner_name
        self.__balance = balance

    def deposite(self, amount):
        if self.__balance > 0:
            self.__balance += amount
            print(f"{amount} deposited successfully!")
        else:
            print("Deposite amount must be positive.")
    
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdraw amount must be positive.")
        elif self.__balance > amount:
            self.__balance -= amount
            print(f"\n{amount} withdraw successfully!\n")
        else:
            print(f"Insufficent balance!")

    def check_balance(self):
        print("Acc No \t Owner Name \t Balance")
        print(f"{self.account_number} \t {self.owner_name} \t {self.__balance}")

p1 = Bank("12345", "Milan Singh", 10_000)

p1.deposite(20_000)
p1.check_balance()
p1.withdraw(50_000)
p1.check_balance()



