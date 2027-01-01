# функції для solve_equation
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