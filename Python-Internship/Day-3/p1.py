class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Amount deposited successfully!")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn successfully!")
        else:
            print("Insufficient balance!")

    def check_balance(self):
        print("Account Holder:", self.name)
        print("Balance:", self.__balance)


account = BankAccount("Shreya", 5000)

account.deposit(2000)
account.withdraw(1000)
account.check_balance()
