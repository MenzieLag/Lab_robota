cities = ['Budapest', 'Rome', 'Istanbul', 'Sydney', 'Kiev', 'Hong Kong']
print(f"{', '.join(cities[:-1])} and {cities[-1]}")
print(max(cities, key=len))