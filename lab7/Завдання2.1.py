def zavd1():
    password='starlink'#Дуже "хороший" спосіб зберігати паролі (=
    authorize=input("Введіть пароль ")
    if authorize==password:
        print("Password accepted.")
    else: print("Sorry, that is the wrong password.")

def zavd2():
    temp=int(input("Введіть температуру: "))
    if temp<=0:
        print("A cold, isn’t it?")
    elif 0<temp<10:
        print("Cool.")
    elif temp>40:
        print("Too hot.")
    else:
        print("Nice weather we’re having.")
    
def zavd3():    
    a=int(input("Перше число:"))
    b=int(input("Друге число: "))
    c=a%b
    if c==0:
        print("true")
    else:
        print("false")
        
def zavd4():    
    sides=int(input("Скільки сторін має ця фігура: "))
    if sides == 0:
        print("That's a circle ")
        
    elif sides == 3 :
        print("That's a triangle.")
        
    elif sides == 4 :
        print("That's a quadrilateral.")
        
    elif sides == 5:
        print("That's a pentagon.")
        
    elif sides == 6:
        print("That's a hexagon.")
        
    else:
        print("That number of sides is not supported by this program.")
    
    
def zavd5():    
    n=int(input("Введіть число: "))
    if 1<=n<=9999:
        gr=n/100
        cp=n%100
        if cp>0:
            print(gr)
        else:
            print(int(gr))
    else:
        print("Такі числа ми не знаємо )=")
        
        
name=int(input("Введіть номер функції: "))
if name==1:
    zavd1()
elif name==2:
    zavd2()
elif name ==3:
    zavd3
elif name ==4:
    zavd4
elif name ==5:
    zavd5