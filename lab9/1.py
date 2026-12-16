a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))
operation = input("Яку операцію виконати +, -, *, /, mod, pow, div: ").strip()

try:
    if operation == "+":
        result = a + b
    elif operation == "-":
        result = a - b
    elif operation == "*":
        result = a * b
    elif operation == "/":
        result = a / b
    elif operation == "mod":
        result = a % b
    elif operation == "pow":
        result = a ** b
    elif operation == "div":
        result = a // b
    else:
        result = None
except ZeroDivisionError:
    print("Ділення на 0")
else:
    if result is None:
        
        print("Невідома операція")
    else:
        print(result)
finally:
    pass
