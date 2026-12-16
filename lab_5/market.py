"""Продаж зілль наприкінці дня та перевірка логічної кінцівки гри."""

from data import MAX_DAYS, MAX_POTION_SLOTS, MAX_POTION_STACK, TARGET_GOLD
from inventory import print_inventory, remove_from_slot


def sell_potions_end_of_day(
    player: dict,
    potion_inv: list[dict],
    all_potions: list[dict],
) -> None:
    """Дозволяє продати зроблені зілля в кінці ігрового дня."""
    price_by_name = {p["name"]: p["price"] for p in all_potions}
    print(f"\n=== КІНЕЦЬ ДНЯ {player['day']}: ПРОДАЖ ЗІЛЛЬ ===")

    while True:
        try:
            print_inventory("Твої зілля", potion_inv, MAX_POTION_SLOTS, MAX_POTION_STACK)
            if not potion_inv:
                print("Зілль для продажу немає.")
                return

            print("1 — Продати слот | 2 — Продати все | 0 — Завершити день")
            choice = int(input("Твій вибір: ").strip())

            if choice == 0:
                return
            if choice == 2:
                earned = 0
                count = 0
                while potion_inv:
                    slot = potion_inv[0]
                    price = price_by_name[slot["name"]]
                    earned += price * slot["qty"]
                    count += slot["qty"]
                    remove_from_slot(potion_inv, 1, slot["qty"])
                player["gold"] += earned
                print(f"[Продано все] {count} шт. за {earned} золота!")
                return
            if choice == 1:
                slot_num = int(input("Номер слоту: ").strip())
                max_qty = potion_inv[slot_num - 1]["qty"]
                qty = int(input(f"Скільки продати (1-{max_qty}): ").strip())
                sold = remove_from_slot(potion_inv, slot_num, qty)
                earned = price_by_name[sold["name"]] * qty
                player["gold"] += earned
                print(f"[Продано] {sold['name']} x{qty} за {earned} золота!")
            else:
                print("[Помилка] Обери 0, 1 або 2.")
        except (ValueError, IndexError, RuntimeError) as err:
            print(f"[Помилка продажу] {err}")


def check_ending(player: dict, day_finished: bool = False) -> str | None:
    """Перевіряє умови перемоги або поразки; повертає текст фіналу або None."""
    if player["hp"] <= 0:
        return (
            f"ПОРАЗКА! Здоров'я впало до 0 після вибуху котла на {player['day']}-й день."
        )
    if player["gold"] >= TARGET_GOLD:
        return (
            f"ПЕРЕМОГА! На {player['day']}-й день ти зібрав {player['gold']} золота "
            f"(ціль {TARGET_GOLD}) і став Головним Алхіміком!"
        )
    if day_finished and player["day"] >= MAX_DAYS:
        return (
            f"ПОРАЗКА! Минуло {MAX_DAYS} днів, а ти зібрав лише {player['gold']}/{TARGET_GOLD} золота."
        )
    return None
