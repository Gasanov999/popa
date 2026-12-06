import random
import time


def print_status(player_hp, dragon_hp, potions):
    print(f"\n[Вы: {player_hp} HP | Зелья: {potions}] VS [Дракон: {dragon_hp} HP]")


def play_game():
    player_hp = 100
    dragon_hp = 150
    potions = 3

    print("=== БИТВА С ДРАКОНОМ ===")
    print("Победите дракона, используя меч, магию или зелья лечения!")

    while player_hp > 0 and dragon_hp > 0:
        print_status(player_hp, dragon_hp, potions)
        print("1. Удар мечом (стабильный урон)")
        print("2. Огненный шар (высокий урон, но есть шанс промаха)")
        print("3. Выпить зелье лечения (+35 HP)")
        choice = input("Ваш ход (1-3): ").strip()

        if choice == "1":
            dmg = random.randint(15, 25)
            dragon_hp -= dmg
            print(f"Вы нанесли {dmg} урона мечом!")
        elif choice == "2":
            if random.random() > 0.35:
                dmg = random.randint(30, 45)
                dragon_hp -= dmg
                print(f"Критическое попадание! Магия нанесла {dmg} урона!")
            else:
                print("Вы промахнулись заклинанием!")
        elif choice == "3":
            if potions > 0:
                heal = min(35, 100 - player_hp)
                player_hp += heal
                potions -= 1
                print(f"Вы восстановили {heal} HP.")
            else:
                print("Зелья закончились! Вы потеряли ход.")
        else:
            print("Неверная команда, вы замешкались!")

        if dragon_hp <= 0:
            break

        time.sleep(0.8)
        dragon_dmg = random.randint(12, 24)
        player_hp -= dragon_dmg
        print(f"Дракон атакует и наносит вам {dragon_dmg} урона!")

    if player_hp > 0:
        print("\nПОБЕДА! Дракон повержен!")
    else:
        print("\nПОРАЖЕНИЕ... Дракон оказался сильнее.")


if __name__ == "__main__":
    play_game()
