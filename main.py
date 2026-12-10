from character import Character
from fight import Action, Attack

if __name__ == "__main__":
    p = Character("Yuuma", 100, 15)
    d = Character("Ender Dragon", 150, 15)
    while p.is_alive() and d.is_alive():
        Attack(p, d).execute()
        print(f"Dragon HP: {d.hp}")
        if d.is_alive():
            Attack(d, p).execute()
            print(f"Player HP: {p.hp}")

    if p.is_alive() and d.is_alive() == False:
        print("Player won!")
    else:
        print("Dragon won!")