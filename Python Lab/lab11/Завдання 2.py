import random

file= open(r"f:\Games\Python Lab\lab11\numbers.txt", "w+")
for _ in range(10):
    file.write(str(random.randint(1, 100)) + "\n")
file.seek(0) 
file_content = file.readlines()
file_output = open(r"f:\Games\Python Lab\lab11\sum_numbers.txt", "w")


count = 0
for f in file_content:
    
    count = int(f)+count
file_output.write(str(count))
print("Сума чисел з файлу numbers.txt = ", count)

file.close()
file_output.close()