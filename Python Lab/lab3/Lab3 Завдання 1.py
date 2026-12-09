import random
rand=str(random.randint(100,999))
print(rand)
sum=0
for digit in rand:
    if digit.isdigit():
        sum += int(digit)
print("Сума цифр:", sum)
