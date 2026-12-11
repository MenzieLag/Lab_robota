import random

def isDigits(number):
    return len(str(number))

def main():
    for i in range(10):
        random_num = random.randint(1, 50000)
        digits_count = isDigits(random_num)
        print(f"Число: {random_num} кількість цифр: {digits_count}")


main()
