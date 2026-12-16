"""Точка входу RPG-гри «Алхімік»: меню та основний цикл на блоках try/except."""

import sys

from alchemy import (
    brew_potion,
    experimental_brew,
    get_available_potions,
    give_daily_ingredients,
)
from data import (
    MAX_DAYS,
    MAX_INGREDIENT_SLOTS,
    MAX_INGREDIENT_STACK,
    MAX_POTION_SLOTS,
    MAX_POTION_STACK,
    START_HP,
    TARGET_GOLD,
    create_ingredients,
    create_potions,
)
from inventory import print_inventory
from market import check_ending, sell_potions_end_of_day


def run_game() -> None:
    """Запускає покроковий ігровий цикл алхіміка."""
    try:
        all_ingredients = create_ingredients()
        all_potions = create_potions()
    except RuntimeError as err:
        print(f"Не вдалося запустити гру: {err}")
        return

    print("=== RPG: АЛХІМІК ===")
    print(f"Ціль: зібрати {TARGET_GOLD} золота за {MAX_DAYS} днів і вижити!")
    try:
        hero_name = input("Ім'я героя (Enter = Елрік): ").strip() or "Елрік"
    except EOFError:
        hero_name = "Елрік"

    player = {"name": hero_name, "day": 1, "gold": 0, "hp": START_HP}
    potion_inv: list[dict] = []
    ingredient_inv: list[dict] = []

    while True:
        print(f"\n================ ДЕНЬ {player['day']}/{MAX_DAYS} ================")
        new_items = give_daily_ingredients(ingredient_inv, all_ingredients)
        print("Отримано +5 інгредієнтів:", ", ".join(new_items))

        while True:
            ending = check_ending(player, day_finished=False)
            if ending:
                print("\n" + "*" * 50)
                print(ending)
                print("*" * 50)
                return

            print(
                f"\n[{player['name']}] HP: {player['hp']} | Золото: {player['gold']}/{TARGET_GOLD} "
                f"| Зілля: {len(potion_inv)}/{MAX_POTION_SLOTS} сл. "
                f"| Інгредієнти: {len(ingredient_inv)}/{MAX_INGREDIENT_SLOTS} сл."
            )
            print("1 — Показати інвентар")
            print("2 — Зварити зілля за рецептом")
            print("3 — Експериментальне варіння (шанс вибуху -35 HP)")
            print("4 — Показати пули (200 інгредієнтів / 50 зілль)")
            print("5 — Завершити день і продати зілля")
            print("0 — Вийти")

            try:
                action = int(input("Дія: ").strip())
                if action == 0:
                    print("Вихід із гри.")
                    return
                if action == 1:
                    print_inventory(
                        "Інгредієнти",
                        ingredient_inv,
                        MAX_INGREDIENT_SLOTS,
                        MAX_INGREDIENT_STACK,
                        all_ingredients,
                    )
                    print_inventory(
                        "Зілля",
                        potion_inv,
                        MAX_POTION_SLOTS,
                        MAX_POTION_STACK,
                    )
                elif action == 2:
                    ready = get_available_potions(ingredient_inv, all_potions, all_ingredients)
                    if not ready:
                        print("Зараз не вистачає інгредієнтів ні на один рецепт.")
                        continue
                    print("\nМожна зварити:")
                    for p in ready:
                        print(f"  #{p['id']:2d} {p['name']} ({' + '.join(p['need'])}) — {p['price']} з.")
                    pid = int(input("Введи #ID зілля (0 — назад): ").strip())
                    if pid == 0:
                        continue
                    cooked = brew_potion(ingredient_inv, potion_inv, pid, all_potions, all_ingredients)
                    print(f"[Зварено] {cooked['name']}!")
                elif action == 3:
                    print_inventory(
                        "Інгредієнти",
                        ingredient_inv,
                        MAX_INGREDIENT_SLOTS,
                        MAX_INGREDIENT_STACK,
                        all_ingredients,
                    )
                    if not ingredient_inv:
                        continue
                    s1 = int(input("Слот 1 (0 — назад): ").strip())
                    if s1 == 0:
                        continue
                    s2 = int(input("Слот 2 (0 — назад): ").strip())
                    if s2 == 0:
                        continue
                    cooked = experimental_brew(player, ingredient_inv, potion_inv, s1, s2, all_potions)
                    print(f"[Експеримент вдався!] Отримано: {cooked['name']}!")
                elif action == 4:
                    print(f"\nУ базі {len(all_ingredients)} різних інгредієнтів і {len(all_potions)} різних зілль.")
                    for p in all_potions:
                        print(f"  #{p['id']:2d} {p['name']} ({' + '.join(p['need'])}) — {p['price']} з.")
                elif action == 5:
                    break
                else:
                    print("[Помилка] Обери пункт від 0 до 5.")
            except (ValueError, RuntimeError, IndexError) as err:
                print(f"[Помилка] {err}")

        sell_potions_end_of_day(player, potion_inv, all_potions)
        ending = check_ending(player, day_finished=True)
        if ending:
            print("\n" + "*" * 50)
            print(ending)
            print("*" * 50)
            return

        player["day"] += 1


def main() -> None:
    """Налаштовує консоль і запускає гру в блоці try/except."""
    try:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        run_game()
    except (KeyboardInterrupt, EOFError):
        print("\nГру завершено.")
    except Exception as err:
        print(f"Критична помилка: {err}")


if __name__ == "__main__":
    main()
