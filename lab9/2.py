try:
    a=int(input("a= "))
    b=int(input("b= "))
    print(a/b)
except ZeroDivisionError:
    print("мене не готували до ділення на 0")
except ValueError:
    print("ви ввели щось не так")
