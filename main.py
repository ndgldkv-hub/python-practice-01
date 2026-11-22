print("КАЛЬКУЛЯТОР")

while True:

    # Ввод первого числа
    while True:
        try:
            a = float(input("Введите первое число: "))
            break
        except ValueError:
            print("Ошибка! Введите число.")


    # Ввод второго числа
    while True:
        try:
            b = float(input("Введите второе число: "))
            break
        except ValueError:
            print("Ошибка! Введите число.")

    # Выбор операции
    operation = input("Введите операцию (+, -, *, /, //, %, ^): ")

    # Выполнение операции
    if operation == "+":
        print("Результат:", a + b)

    elif operation == "-":
        print("Результат:", a - b)

    elif operation == "*":
        print("Результат:", a * b)

    elif operation == "/":
        if b == 0:
            print("Ошибка: делить на ноль нельзя!")
        else:
            print("Результат:", a / b)

    elif operation == "//":
        if b == 0:
            print("Ошибка: делить на ноль нельзя!")
        else:
            print("Результат:", a // b)

    elif operation == "%":
        if b == 0:
            print("Ошибка: делить на ноль нельзя!")
        else:
            print("Результат:", a % b)

    elif operation == "^":
        if a == 0 and b == 0:
            print("Ошибка: 0 в степени 0 не определено!")
        else:
            print("Результат:", a ** b)

    else:
        print("Ошибка: неизвестная операция!")

    # Продолжение работы
    while True:
        answer = input("Хотите выполнить ещё одну операцию? (да/нет): ").lower()

        if answer == "да":
            break

        elif answer == "нет":
            print("Работа калькулятора завершена!")
            exit()

        else:
            print("Ошибка! Введите да или нет.")
