app_running = True
while(app_running == True):
    # запитуємо доданки та суму
    a = input("Перше число (або x): ")
    b = input("Друге число (або x): ")
    result = input("Результат: ")
    operation = input("Який знак стоїть між двома числами(доступними знаками є + та -): ")

    # зменшуємо всі змінні
    a = a.strip().lower()
    b = b.strip().lower()
    result = result.strip().lower()
    operation = operation.strip().lower()

    if operation != "+" and operation != "-":
        print("Можна вводити лише + або -!")

    # перевірка правильності вводу даних
    x_count = (a == "x") + (b == "x") # має вийти 1, бо true + false = 1
    if x_count != 1:
        print("Потрібно ввести один X!")
    else:
        try:
            if a != "x":
                a = float(a)
            if b != "x":
                b = float(b)
            result = float(result)
        except ValueError:
            print("Можна вводити лише числа або X!")
        else:
            print(f"Дані введено правильно. \nВи ввели: {a} {operation} {b} = {result}")

            # перевіряємо умови для визначення "X"

            # якщо operation == "+"
            if operation == "+":
                # якщо a == x
                if a == "x" and b != "x":
                    x = result - float(b)
                
                # якщо b == x
                elif b == "x" and a != "x":
                    x = result - float(a)

            # якщо operation == "-"
            elif operation == "-":
                # якщо a == x
                if a == "x" and b != "x":
                    x = result + float(b)
                
                # якщо b == x
                elif b == "x" and a != "x":
                    x = float(a) - result
            
            # якщо помилка
            else:
                print("Не можна вводити два числа X, або ви не ввели X, або не ввели знак між числами!")

            # виводимо результат
            print(f"X = {x}")
    continue_app = input("Продовжити? (y/n): ").strip().lower()
    if continue_app == "n":
        app_running = False