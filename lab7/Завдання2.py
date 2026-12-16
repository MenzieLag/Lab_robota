
def zavd1():
    a= int(input("Введіть перше число "))
    b= int(input("Введіть друге число "))
    c= int(input("Введіть третє число "))
    print(f"{a+b+c}\n{(a*b*c)}\n{(a**(b-c))}")


def zavd2():
    name= input("Введіть назву мережі ")
    balance= int(input("Введіть суму балансу "))
    print(f"Hello, {name} subscriber! Your current balance is {balance:.2f} UAH.\nДе ти береш гроші? - В тумбочці!")



def zavd3():
    a= float(input("Введіть перше число "))
    b= float(input("Введіть друге число "))
    c= float(input("Введіть третє число "))
    print(f"{a:.2f}\n{b:.2f}\n{c:.2f}")



def zavd4():
    a= input("Введіть перше число ")
    print(f"{float(a)}\n{int(float(a))}")

def zavd5():
    a= int(input("Введіть число "))
    b= (input("Введіть текст "))
    c= float(input("Введіть третє число "))
    print(f"{type(a)}\n{type(b)}\n{type(c)}")

def zavd6():
    a= int(input("Введіть перше число "))
    b= int(input("Введіть друге число "))
    c= int(input("Введіть третє число "))
    print(f"{a:.3f}\n{b:.3f}\n{c:.3f}")
    
nomer=int(input("Введіть номер завдання від 1 до 6: "))
if nomer== 1:
    zavd1()
elif nomer== 2:
    zavd2()
elif nomer== 3:
    zavd3()
elif nomer== 4:
    zavd4()
elif nomer== 5:
    zavd5()
elif nomer== 6:
    zavd6()
