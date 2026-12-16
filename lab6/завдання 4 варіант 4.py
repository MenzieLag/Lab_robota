things = {'key': 3, 'mace': 1, 'gold coin': 24, 'lantern': 1, 'stone': 10}

print('Equipment:', ' '.join(f'{value} {key}' for key, value in things.items()), 'Total number of things:', sum(things.values()))