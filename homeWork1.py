


class Animals:

    def __init__(self, name, species, sound):
        self.name = name
        self.species = species
        self.sound = sound

    def describe(self):
        print(f'{self.name}  is a {self.species} '
              f'it makes a sound  {self.sound}')

delf = Animals('Delf', 'fish','khhh')
masha = Animals('Masha', 'dog', 'gav')

print(delf.describe())
print(masha.describe())
