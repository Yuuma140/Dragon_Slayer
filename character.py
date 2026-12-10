class Character:
    def __init__(self, name, hp, power):
        self.name = name
        self.hp = hp
        self.power = power
        self.defending = False

    def take_dmg(self, amount):
        if self.defending:
            amount //= 2
        self.hp = max(0, self.hp - amount)

    def is_alive(self):
        return self.hp > 0

class Player(Character):
    pass

class Dragon(Character):
    pass