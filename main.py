from character import Character
from fight import Attack, Defend

def ask_player_action(player, enemy):
    while True:
        action = input("Attack or Defend? (att/def): ")
        if action.strip().lower() == "att":
            return Attack(player, enemy)
        elif action.strip().lower() == "def":
            return Defend(player, enemy)
        else:
            print("Please type att or def.")

if __name__ == "__main__":
    p = Character("Yuuma", 100, 15)
    d = Character("Ender Dragon", 150, 15)
    while p.is_alive() and d.is_alive():
        action = ask_player_action(p, d)
        action.execute()
        print(f"Dragon HP: {d.hp}")
        if d.is_alive():
            Attack(d, p).execute()
            print(f"Player HP: {p.hp}")
        p.end_defense()

    if p.is_alive():
        print("Player won!")
    else:
        print("Dragon won!")