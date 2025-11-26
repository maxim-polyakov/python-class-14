class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def __str__(self):
        return f"Баланс: {self.balance} руб."

    def deposit(self, amount):
        """Пополняет счет на указанную сумму"""
        if amount > 0:
            self.balance += amount
            print(f"Успешно пополнено: {amount} руб.")
        else:
            print("Ошибка: сумма для пополнения должна быть положительной")

    def withdraw(self, amount):
        """Снимает деньги со счета, если достаточно средств"""
        if amount <= 0:
            print("Ошибка: сумма для снятия должна быть положительной")
            return False
        elif amount > self.balance:
            print(f"Ошибка: недостаточно средств. Текущий баланс: {self.balance} руб.")
            return False
        else:
            self.balance -= amount
            print(f"Успешно снято: {amount} руб.")
            return True