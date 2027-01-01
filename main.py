app_running = True
while(app_running == True):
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
                # якщо a == x
                if a == "x":
                    x = result - b
                
                # якщо b == x
                elif b == "x":
                    x = result - a

            # віднімання
            elif operation == "-":
                # якщо a == x
                if a == "x":
                    x = result + b
                
                # якщо b == x
                elif b == "x":
                    x = a - result

            # множення
            elif operation == "*":
                #перевірка на нуль
                if (a == "x" and b == 0) or (b == "x" and a == 0):
                    if result == 0:
                        print("X може бути будь-яким числом, бо будь-яке число помножене на 0 дає 0.")
                    else:
                        print("Рівняння не має розв'язків.")
                    
                # якщо a == x
                elif a == "x":
                    x = result / b
                
                # якщо b == x
                elif b == "x":
                    x = result / a

            # ділення
            elif operation == "/":
                # якщо a == x
                if a == "x":
                    if b == 0:
                        print("Ділення на нуль неможливе.")
                    else:
                        x = result * b

                # якщо b == x
                elif b == "x":
                    if a == 0 and result == 0:
                        print("X може бути будь-яким числом(крім нуля).") 
                    elif a == 0 or result == 0:
                        print("Рівняння не має розв'язків.")
                    else:
                        x = a / result

            # виводимо результат
            if x is not None:
                print(f"X = {x:g}")
    while app_running:
        continue_app = input("Продовжити? (y/n): ").strip().lower()
        if continue_app == "n":
            app_running = False
        elif continue_app == "y":
            break
        else:
            print("Будь ласка, введіть 'y' або 'n'.")