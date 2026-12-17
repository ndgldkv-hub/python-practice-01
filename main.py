import argparse                                        # подключаем разбор аргументов командной строки,
import sys                                             # sys — для argv и exit,
from datetime import datetime                          # datetime — чтобы ставить время в лог.


# --- ФУНКЦИЯ ДЛЯ ЗАПИСИ ОШИБОК В ЛОГ ---
def log_error(exc_type, exc_value, message):           # функция принимает тип ошибки, её текст и контекст,
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S") # берём текущее время в читаемом формате,
    log_entry = f"[{now}] {exc_type}:\n{exc_value}\nMessage: {message}\n\n"  # собираем из них одну строку записи

    with open("errors.log", "a", encoding="utf-8") as file:  # открываем лог в режиме дозаписи, чтобы не стирать старое,
        file.write(log_entry)                          # и дописываем новую запись в конец.


def calculate(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0: raise ZeroDivisionError("Division by zero.")
        return a / b
    elif operation == "//":
        if b == 0: raise ZeroDivisionError("Division by zero.")
        return a // b
    elif operation == "%":
        if b == 0: raise ZeroDivisionError("Division by zero.")
        return a % b
    elif operation == "^":
        if a == 0 and b == 0: raise ValueError("0 to the power of 0 is undefined.")
        return a ** b
    else:
        raise ValueError(f"Unknown operation: {operation}")


# РЕЖИМ 1: КОМАНДНАЯ СТРОКА
def run_cli_mode():
    # описываю интерфейс командной строки
    parser = argparse.ArgumentParser(description="Консольный калькулятор")  # создаём парсер, который всё разберёт за нас,

    parser.add_argument("num1", type=str, help="Первое число")   # первым позиционным аргументом идёт первое число,
    parser.add_argument("num2", type=str, help="Второе число")   # вторым — второе число,

    parser.add_argument("--operation", type=str, required=True,  # операция передаётся флагом и обязательна,
                        choices=["+", "-", "*", "/", "//", "%", "^",          # принимаем и символы, и слова,
                                 "add", "subtract", "multiply", "divide",
                                 "сложить", "вычесть", "умножить", "разделить"],
                        help="Математическая операция")                        # подсказка появится в --help,
    parser.add_argument("--precision", type=int, default=2, help="Количество знаков после запятой")  # точность округления по умолчанию 2,
    parser.add_argument("--verbose", action="store_true", help="Выводить подробную информацию")  # а этот флаг включает подробный вывод.

    args = parser.parse_args()

    try:
        a = float(args.num1)                           # пробуем превратить первое число в float
        b = float(args.num2)                           # и второе тоже
    except ValueError:                                 # но если пользователь ввёл не число
        log_error("ValueError", "Invalid input value.", "Error while converting input to float.")  # фиксируем это в логе,
        print("Ошибка: Некорректный ввод чисел. Проверьте аргументы.")  # говорим об этом пользователю,
        sys.exit(1)                                    # и завершаем программу с кодом ошибки

    op_map = {"add": "+", "subtract": "-", "multiply": "*", "divide": "/",
              "сложить": "+", "вычесть": "-", "умножить": "*", "разделить": "/"}  # словарь переводит слова в символы
    op = op_map.get(args.operation, args.operation)    # а get оставляет символ как есть, если слова в словаре нет

    if args.verbose:                                   # если пользователь попросил подробный вывод
        print(f"First number: {a}")                    # показываем первое число
        print(f"Second number: {b}")                   # второе число
        print(f"Operation: {args.operation}")          # и саму операцию

    try:
        result = calculate(a, b, op)                   # теперь считаем результат
        if isinstance(result, float):                  # если он получился дробным
            result = round(result, args.precision)     # округляем до заданной точности
        print(f"Result: {result}")                     # и выводим ответ
    except ZeroDivisionError as e:                     # если случилось деление на ноль
        log_error("ZeroDivisionError", "Division by zero.", f"Error while performing division.")  # пишем в лог
        print(f"Ошибка: {e}")                          # сообщаем пользователю
    except ValueError as e:                            # если операция оказалась неизвестной
        log_error("ValueError", str(e), f"Error while performing operation '{args.operation}'.")  # тоже логируем
        print(f"Ошибка: {e}")                          # и выводим сообщение


# РЕЖИМ 2: ИНТЕРАКТИВНЫЙ
def run_interactive_mode():                            # а здесь калькулятор общается с пользователем через input
    print("КАЛЬКУЛЯТОР (Интерактивный режим)")
    while True:
        try:
            a_str = input("Введите первое число: ")
            a = float(a_str)

            b_str = input("Введите второе число: ")
            b = float(b_str)

            operation = input("Введите операцию (+, -, *, /, //, %, ^): ")

            result = calculate(a, b, operation)
            print("Результат:", result)

        except ValueError as e:
            if "could not convert" in str(e):          # смотрим, это ошибка преобразования в число?
                log_error("ValueError", "Invalid input value.", "Error while converting input to float.")  # тогда логируем именно её,
                print("Ошибка! Введите число.")        # и просим ввести число заново
            else:                                      # иначе это ошибка самой операции
                log_error("ValueError", str(e), "Error while performing operation.")  # её тоже пишем в лог
                print(f"Ошибка: {e}")                  # и показываем пользователю
            continue                                   # в обоих случаях возвращаемся к началу цикла
        except ZeroDivisionError as e:                 # если поймали деление на ноль
            log_error("ZeroDivisionError", "Division by zero.", "Error while performing division.")  # логируем
            print(f"Ошибка: {e}")                      # сообщаем
            continue                                   # и тоже начинаем заново

        while True:                                    # после успешной операции спрашиваем, продолжаем ли:
            answer = input("Хотите выполнить ещё одну операцию? (да/нет): ").lower()
            if answer == "да":
                break                                  # выходим во внешний цикл за новой операцией
            elif answer == "нет":
                print("Работа калькулятора завершена!")
                sys.exit()                             # завершаем программу
            else:
                print("Ошибка! Введите да или нет.")


# --- ТОЧКА ВХОДА ---
if __name__ == "__main__":                             # этот блок сработает только при прямом запуске файла
    if len(sys.argv) > 1:                              # если в командной строке есть аргументы
        run_cli_mode()                                 # запускаем режим CLI
    else:                                              # а если аргументов нет
        run_interactive_mode()                         # запускаем интерактивный режим