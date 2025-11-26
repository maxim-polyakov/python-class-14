import BankAccount

# Демонстрация работы класса
if __name__ == "__main__":
    # Создаем банковские счета
    account1 = BankAccount.BankAccount()  # Баланс по умолчанию 0
    account2 = BankAccount.BankAccount(1000)  # Начальный баланс 1000

    print("=== Демонстрация работы с account1 ===")
    print(account1)

    # Пополняем счет
    account1.deposit(500)
    print(account1)

    # Пытаемся снять больше, чем есть
    account1.withdraw(600)
    print(account1)

    # Снимаем допустимую сумму
    account1.withdraw(300)
    print(account1)

    # Пытаемся снять отрицательную сумму
    account1.withdraw(-100)
    print(account1)

    print("\n=== Демонстрация работы с account2 ===")
    print(account2)

    # Пополняем счет
    account2.deposit(200)
    print(account2)

    # Снимаем деньги
    account2.withdraw(800)
    print(account2)