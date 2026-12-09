def find_big_number(a, b):
    if a > b:
        return a
    elif b > a:
        return b
    else:
        return "equal"
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
print(find_big_number(a, b))
