count= int(input("введіть кількість елементів "))
a = {number for number in range(1,count)}
b={1,3,67,34,25,15,6}
def second():
    return(list(a)[::2])
    
def sorting():
    return sorted(a&b)
print(second())
print(sorting())

    