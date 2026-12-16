import matplotlib.pyplot as plt

gender_labels = ["Дівчата", "Хлопці"]
gender_counts = [0, 2]

covid_labels = ["Рівненщина", "Вся Україна"]
covid_counts = [50, 992]

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

axes[0, 0].pie(gender_counts, labels=gender_labels, autopct="%1.1f%%")
axes[0, 0].set_title("Стать (кругова)")

axes[0, 1].bar(gender_labels, gender_counts)
axes[0, 1].set_title("Стать (гістограма)")



axes[1, 0].pie(covid_counts, labels=covid_labels, autopct="%1.1f%%")
axes[1, 0].set_title("COVID-19 (кругова)")

axes[1, 1].bar(covid_labels, covid_counts)
axes[1, 1].set_title("COVID-19 (гістограма)")

plt.tight_layout()
plt.show()
