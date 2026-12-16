n=int(input())
if 1<=n<=9999:
    gr=n/100
    cp=n%100
    if cp>0:
        print(gr)
    else:
        print(int(gr))
else:
    print("Такі числа ми не знаємо )=")