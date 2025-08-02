
class Hero:
    def __init__(self, name, lvl, hl):
        self.name  = name
        self.lvl = lvl
        self.hl = hl

    def action(self):
        print(f'{self.name} base action!')


kirito = Hero('Kirito', 100, 1000)
asuna = Hero('Asuna', 100, 900)

print(kirito.hl)

kirito.action()
asuna.action()




















