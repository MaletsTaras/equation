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

# головна функція розв'язання рівняння
def solve_equation(a, b, result, operation):
    if operation == "+":
        return solve_add(a, b, result)

    elif operation == "-":
        return solve_subtract(a, b, result)

    elif operation == "*":
        return solve_multiply(a, b, result)

    elif operation == "/":
        return solve_division(a, b, result)
    else:
        return None, "Невідома операція."

def validate_input(a, b, result, operation):
    # перевірка правильності вводу даних
    x_count = (a == "x") + (b == "x") # має вийти 1, бо true + false = 1

    if operation not in ("+", "-", "*", "/"):
        return None, None, None, "Можна вводити лише +, -, * або /!"
    
    elif x_count != 1:
        return None, None, None, "Потрібно ввести один X!"
    else:
        try:
            if a != "x":
                a = float(a)
                
            if b != "x":
                b = float(b)
                
            result = float(result)
        except ValueError:
            return None, None, None, "Операнди мають бути числами або X, а результат — числом."
    return a, b, result, None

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

    a, b, result, error = validate_input(a, b, result, operation)

    if error is not None:
        print(error)
    else:
        a_display = a if a == "x" else f"{a:g}" # форматування числа без зайвих нулів після коми
        b_display = b if b == "x" else f"{b:g}" # форматування числа без зайвих нулів після коми

        print(f"Дані введено правильно. \nВи ввели: {a_display} {operation} {b_display} = {result:g}")

        # запис результату
        x, message = solve_equation(a, b, result, operation)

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