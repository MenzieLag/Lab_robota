import os
imdb = [
    {
        'title': 'Lord of the Rings: Two towers',
        'year': 2002,
        'rating': 8.7},
    {
        'title': 'Matrix',
        'year': 1999,
        'rating': 8.7},
    {
        'title': 'Interstellar',
        'year': 2014,
        'rating': 8.5},
    {
        'title': 'Back to the Future',
        'year': 1985,
        'rating': 8.5},
    {
        'title': 'Logan: Wolverine',
        'year': 2017,
        'rating': 8.1}
]

file= open(r"f:\Games\Python Lab\lab11\imdb.csv", "w+")
for movie in imdb:
    file.write(str(movie) + "\n")
file.flush()
print(os.path.realpath(file.name))
print("розмір файлу: ", os.path.getsize(r"f:\Games\Python Lab\lab11\imdb.csv"),"байт")
name = input("Введіть назву фільму: ")
file.seek(0)
for line in file:
    if name in line:
        print("Знайдено фільм:", line.strip().strip("{}").replace("'", ""))
    
file.close()