import random as rand

a = [rand.randint(-100, 100) for i in range(21)]

print(a)
b= [i for i in a if i>0]
dobutok=b[2]*b[4]*b[6]
print(b[2],b[4],b[6])
print(dobutok)