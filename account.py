class Account:
    def __init__(self,user, cardNum, balance):
        self.user = user
        self.cardNum = cardNum
        self.balance = balance

    def get_balance(self):
        return self.balance

    def set_balance(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Не достаточно средств!")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
        else:
            print("Сумма депозита должна быть положительной!")

    def __str__(self):
        return f"Счет пользователя {self.user} (Баланс: {self.balance})"

    def __bool__(self):
        return self.balance > 0

    def __add__(self, amount):
        return Account(self.user, self.cardNum, self.balance + amount * 5 / 100)