# функції на майбутнє
def solve_add(a, b, result):
    # якщо a == x
    if a == "x":
        return result - b, None             
    # якщо b == x
    elif b == "x":
        return result - a, None

def solve_subtract(a, b, result):
    # якщо a == x
    if a == "x":
        return result + b, None
    # якщо b == x
    elif b == "x":
        return a - result, None

def solve_multiply(a, b, result):
    #перевірка на нуль
    if (a == "x" and b == 0) or (b == "x" and a == 0):
        if result == 0:
            return None, "X може бути будь-яким числом, бо будь-яке число помножене на 0 дає 0."
        else:
            return None, "Рівняння не має розв'язків."

    # якщо a == x
    elif a == "x":
        return result / b, None
    # якщо b == x
    elif b == "x":
        return result / a, None

def solve_division(a, b, result):
    # якщо a == x
    if a == "x":
        if b == 0:
            return None, "Ділення на нуль неможливе."
        else:
            return result * b, None
    
    # якщо b == x
    elif b == "x":
        if a == 0 and result == 0:
            return None, "X може бути будь-яким числом(крім нуля)."
        elif a == 0 or result == 0:
            return None, "Рівняння не має розв'язків."
        else:
            return a / result, None

app_running = True
while app_running:
    # запитуємо доданки та суму
    a = input("Перше число (або x): ")
    b = input("Друге число (або x): ")
    result = input("Результат: ")
    operation = input("Який знак стоїть між двома числами(+, -, *, /): ")

    # зменшуємо всі змінні
    a = a.strip().lower()
    b = b.strip().lower()
    result = result.strip().lower()
    operation = operation.strip().lower()

    # оголошення потрібних змінних
    x = None
    message = None
    a_display = a
    b_display = b

    # перевірка правильності вводу даних
    x_count = (a == "x") + (b == "x") # має вийти 1, бо true + false = 1

    if operation not in ("+", "-", "*", "/"):
        print("Можна вводити лише +, -, * або /!")
    
    elif x_count != 1:
        print("Потрібно ввести один X!")
    else:
        try:
            if a != "x":
                a = float(a)
                a_display = f"{a:g}" # форматування числа без зайвих нулів після коми
            if b != "x":
                b = float(b)
                b_display = f"{b:g}" # форматування числа без зайвих нулів після коми
            result = float(result)
        except ValueError:
            print("Можна вводити лише числа або X!")
        else:
            print(f"Дані введено правильно. \nВи ввели: {a_display} {operation} {b_display} = {result:g}")

            # додавання
            if operation == "+":
                x, message = solve_add(a, b, result)

            # віднімання
            elif operation == "-":
                x, message = solve_subtract(a, b, result)

            # множення
            elif operation == "*":
                x, message = solve_multiply(a, b, result)

            # ділення
            elif operation == "/":
                x, message = solve_division(a, b, result)

            # виводимо результат
            if x is not None:
                print(f"X = {x:g}")
            elif message is not None:
                print(message)
    while app_running:
        continue_app = input("Продовжити? (y/n): ").strip().lower()
        if continue_app == "n":
            app_running = False
        elif continue_app == "y":
            break
        else:
            print("Будь ласка, введіть 'y' або 'n'.")