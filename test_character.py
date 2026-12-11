from character import Character

def test_defending_halves_damage():
    c = Character("Yuuma", 100, 10)
    c.defending = True
    c.take_dmg(40)
    assert c.hp == 80

def test_defense_reset():
    c = Character("Yuuma", 100, 10)
    c.defending = True
    c.end_defense()
    assert not c.defending

def test_hp_never_below_zero():
    c = Character("Yuuma", 100, 10)
    c.take_dmg(200)
    assert c.hp == 0

if __name__ == "__main__":
    test_defending_halves_damage()
    test_defense_reset()
    test_hp_never_below_zero()
    print("All tests passed!")