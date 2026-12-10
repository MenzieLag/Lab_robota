import random

file= open(r"f:\Games\Python Lab\lab11\zavd3.txt", "w+")
for _ in range(10):
    file.write(str(random.randint(1, 100)) + "\n")
file.seek(0) 
file_content = file.readlines()
sorted_numbers = sorted([int(f) for f in file_content])
print("Відсортовані числа: ", *sorted_numbers)


file.close()