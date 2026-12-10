file= open(r"f:\Games\Python Lab\lab11\input.txt", "r")
file_content = file.readlines()
file_output = open(r"f:\Games\Python Lab\lab11\output.txt", "w")
print(file_content)
for f in file_content:
    print(f)
    if "Thirty" in f:
        file_output.write(f)
file.close()
file_output.close()