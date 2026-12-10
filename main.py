from player import Player
from fight import Action, Attack

if __name__ == "__main__":
    player1 = Player("Yuuma", 100, 25)
    player1.defending = True
    player1.take_dmg(40)
    assert player1.hp == 80