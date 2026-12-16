def factorial(x):
    if x == 0 or x == 1:
        return 1
    else:
        return (x * factorial(x - 1))


try:
    num = int(input("Введіть число: "))
    if num <0:
        print("Тільки додатні числа")
    else:
        print("The factorial of", num, "is", factorial(num))
        
except ValueError:
    print("потрібно ввести ціле число")
except RecursionError:
    print("число занадто велике")
