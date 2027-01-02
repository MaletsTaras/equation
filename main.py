# імпорт функцій з інших файлів
from solver import solve_equation
from validator import validate_input

# функція для вводу і нормалізації даних
def read_input():
    # запитуємо дані
    a = input("Перше число (або x): ")
    b = input("Друге число (або x): ")
    result = input("Результат: ")
    operation = input("Який знак стоїть між двома числами(+, -, *, /): ")

    # нормалізація вводу
    a = a.strip().lower().replace(",", ".")
    b = b.strip().lower().replace(",", ".")
    result = result.strip().lower().replace(",", ".")
    operation = operation.strip().lower()

    return a, b, result, operation

# функція для запиту продовження роботи програми
def ask_continue():
    while True:
        answer = input("Продовжити? (y/n): ").strip().lower()
        if answer == "y":
            return True
        elif answer == "n":
            return False
        else: 
            print("Будь ласка, введіть 'y' або 'n'.")


# головна функція
def main():
    app_running = True
    while app_running:
        a, b, result, operation = read_input()

        a, b, result, error = validate_input(a, b, result, operation)

        if error is not None:
            print(error)
        else:
            a_display = a if a == "x" else f"{a:.15g}" # форматування числа без зайвих нулів після коми
            b_display = b if b == "x" else f"{b:.15g}" # форматування числа без зайвих нулів після коми

            print(f"Дані введено правильно. \nВи ввели: {a_display} {operation} {b_display} = {result:.15g}")

            # запис результату
            x, message = solve_equation(a, b, result, operation)

            # виводимо результат
            if x is not None:
                print(f"X = {x:.15g}")
            elif message is not None:
                print(message)

        app_running = ask_continue()

if __name__ == "__main__":
    main()