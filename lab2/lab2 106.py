temp=int(input())
if temp<=0:
    print("A cold, isn’t it?")
elif 0<temp<10:
    print("Cool.")
elif temp>40:
    print("Too hot.")
else:
    print("Nice weather we’re having.")