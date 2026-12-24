def withdraw(balance, amount):
    if type(balance) != int and type(balance) != float:
        raise TypeError("Баланс должен быть числом!")
    if type(amount) != int and type(amount) != float:
        raise TypeError("Сумма должна быть числом!")

    if amount <= 0:
        raise ValueError("Сумма должна быть положительной")
    if amount > balance:
        raise ValueError("Недостаточно средств")
    return balance - amount

assert withdraw(1000, 300) == 700
assert withdraw(1000, 1000) == 0