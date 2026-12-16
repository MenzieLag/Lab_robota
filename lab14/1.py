import random
from pathlib import Path
class Cat:
    def __init__(self, name="Filemon", fav_toys=["mice"], not_fav_toys=["dog"]):
        self._name = name
        self._fav_toys = list(fav_toys)
        self._not_fav_toys = [
            t for t in not_fav_toys if t not in self._fav_toys
        ]
        self._seen_toys = []

    @property
    def name(self):
        return self._name

    @property
    def fav_toys(self):
        return list(self._fav_toys)

    @property
    def not_fav_toys(self):
        return list(self._not_fav_toys)

    def say_hello(self):
        print("Мяу!")

    def introduce_yourself(self):
        print(f"Мяу! Мене звати {self._name}.")

    def like_toys(self):
        print(f"Улюблених іграшок {len(self._fav_toys)} це: {", ".join(self._fav_toys)}")

    def dislike_toys(self):
        print(f"Ненавидить іграшок {len(self._not_fav_toys)} це: {", ".join(self._not_fav_toys)}")

    def describe_toy(self, toy, liked=False):
        if toy in self._fav_toys:
            print(f"{toy} - улюблена іграшка")
        elif toy in self._not_fav_toys:
            print(f"ненавиджу {toy}")
        elif toy in self._seen_toys:
            self._seen_toys.remove(toy)
            self._not_fav_toys.append(toy)
            print(f"Я бачив {toy} тепер вона мені не подобається")
        elif liked:
            self._fav_toys.append(toy)
            print(f"Нова іграшка {toy} Вона мені подобається!")
        else:
            self._seen_toys.append(toy)
            print(f"Нова іграшка {toy}. Запамятаю її")

    def take_offense(self, toy):
        if toy in self._fav_toys:
            self._fav_toys.remove(toy)
            if toy not in self._not_fav_toys:
                self._not_fav_toys.append(toy)
            print(f"Я образився на {toy} Тепер я ненавиджу цю іграшку")
        else:
            print(f"{toy} і так не була серед моїх улюблених")

'''
cat = Cat()
cat.say_hello()
cat.introduce_yourself()
cat.like_toys()
cat.dislike_toys()
cat.describe_toy("ball", liked=True)
cat.describe_toy("box")
cat.describe_toy("box")
cat.take_offense("mice")
cat.like_toys()
cat.dislike_toys()
'''




def load_toys(filename="toys.txt"):
    path=Path(__file__).parent / filename
    toys = []
    with open(path, "r") as file:
        for line in file:
            toy = line.strip()
            if toy:
                toys.append(toy)
    return toys

def run_simulation(cat, toys, steps=100):

    for _ in range(steps):
        toy = random.choice(toys)
        action = random.randint(1,15)

        if action <= 9:
            continue
        elif action <= 14:
            cat.describe_toy(toy, liked=True)
        else:
            cat.take_offense(toy)


cat = Cat()
cat.say_hello()
cat.introduce_yourself()

boxes = load_toys("toys.txt")
run_simulation(cat, boxes, steps=100)

print("\n- Підсумок після прогулянки -")
cat.like_toys()
cat.dislike_toys()