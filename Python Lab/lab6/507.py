to_do = {"today": ["Make a compliment to a friend", "Call your grandparents", "Embrace parents"], "tomorrow": ["Feed the birds in the park", "Give unnecessary things to those who need them", "Smile"]
}

for day in to_do:
    print(day + ":")
    print(*to_do[day], sep="\n")
