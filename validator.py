import math # для перевірки на скінченність чисел isfinite
# функція валідатор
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
    # перевірка на скінченність чисел
    if not all(math.isfinite(value) for value in (a, b, result) if value != "x"): 
        return None, None, None, "Числа повинні бути скінченними!"
    return a, b, result, None