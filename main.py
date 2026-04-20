from account import Account

acc = Account("John Doe", "1234-5678-9012-3456", 1000)

while True:
    print("1. Показать баланс")
    print("2. Пополнить счет")
    print("3. Снять со счета")
    print("0. Выйти")

    choice = input("Выберите действие: ")

    if choice == "1":
        print(acc)
    elif choice == "2":
        amount = float(input("Введите сумму для пополнения: "))
        acc.deposit(amount)
        print(acc)
    elif choice == "3":
        amount = float(input("Введите сумму для снятия: "))
        acc.withdraw(amount)
        print(acc)
    elif choice == "0":
        break
    else:
        print("Неверный выбор. Попробуйте снова.")