"""Алхімія: щоденна видача +5 інгредієнтів, варіння зілль та експерименти."""

import random

from data import (
    DAILY_INGREDIENTS,
    MAX_INGREDIENT_SLOTS,
    MAX_INGREDIENT_STACK,
    MAX_POTION_SLOTS,
    MAX_POTION_STACK,
)
from inventory import add_item, remove_by_name, remove_from_slot


def give_daily_ingredients(
    ingredient_inv: list[dict],
    all_ingredients: dict[str, str],
) -> list[str]:
    """Видає +5 випадкових інгредієнтів на початку ігрового дня."""
    names_list = list(all_ingredients.keys())
    received: list[str] = []

    for _ in range(DAILY_INGREDIENTS):
        chosen = random.choice(names_list)
        try:
            add_item(
                ingredient_inv,
                chosen,
                1,
                MAX_INGREDIENT_SLOTS,
                MAX_INGREDIENT_STACK,
            )
            received.append(chosen)
        except RuntimeError as err:
            print(f"[Попередження] Не вдалося взяти «{chosen}»: {err}")

    return received


def find_ingredients_for_potion(
    ingredient_inv: list[dict],
    potion: dict,
    all_ingredients: dict[str, str],
) -> list[str]:
    """Підбирає потрібні інгредієнти з сумки за групами рецепту."""
    try:
        # Копіюємо доступну кількість кожного предмета, щоб не порахувати один двічі.
        available: dict[str, int] = {}
        for slot in ingredient_inv:
            available[slot["name"]] = available.get(slot["name"], 0) + slot["qty"]

        chosen: list[str] = []
        for needed_group in potion["need"]:
            found = None
            for item_name, qty in available.items():
                if qty > 0 and all_ingredients[item_name] == needed_group:
                    found = item_name
                    available[item_name] -= 1
                    break
            if found is None:
                raise ValueError(f"Бракує інгредієнта типу «{needed_group}».")
            chosen.append(found)
        return chosen
    except (KeyError, ValueError):
        raise


def get_available_potions(
    ingredient_inv: list[dict],
    all_potions: list[dict],
    all_ingredients: dict[str, str],
) -> list[dict]:
    """Повертає список зілль, які зараз можна зварити."""
    ready: list[dict] = []
    for potion in all_potions:
        try:
            find_ingredients_for_potion(ingredient_inv, potion, all_ingredients)
            ready.append(potion)
        except ValueError:
            continue
    return ready


def brew_potion(
    ingredient_inv: list[dict],
    potion_inv: list[dict],
    potion_id: int,
    all_potions: list[dict],
    all_ingredients: dict[str, str],
) -> dict:
    """Варить зілля за номером рецепту, списуючи інгредієнти в блоці try/except."""
    try:
        if potion_id < 1 or potion_id > len(all_potions):
            raise ValueError(f"Зілля з номером {potion_id} не існує.")

        potion = all_potions[potion_id - 1]
        used_items = find_ingredients_for_potion(ingredient_inv, potion, all_ingredients)

        # Спочатку додаємо зілля: якщо інвентар зілль повний, інгредієнти не пропадуть.
        add_item(
            potion_inv,
            potion["name"],
            1,
            MAX_POTION_SLOTS,
            MAX_POTION_STACK,
        )
        for item_name in used_items:
            remove_by_name(ingredient_inv, item_name, 1)

        return potion
    except (ValueError, RuntimeError):
        raise


def experimental_brew(
    player: dict,
    ingredient_inv: list[dict],
    potion_inv: list[dict],
    slot_a: int,
    slot_b: int,
    all_potions: list[dict],
) -> dict:
    """Ризиковане варіння з 2 слотів: або випадкове зілля, або вибух котла (-35 HP)."""
    try:
        total_slots = len(ingredient_inv)
        if total_slots == 0:
            raise RuntimeError("Немає інгредієнтів для експерименту.")
        if slot_a < 1 or slot_a > total_slots or slot_b < 1 or slot_b > total_slots:
            raise IndexError("Вказано неіснуючий слот.")
        if slot_a == slot_b and ingredient_inv[slot_a - 1]["qty"] < 2:
            raise ValueError("У цьому слоті менше 2 інгредієнтів.")

        first = remove_from_slot(ingredient_inv, slot_a, 1)
        second_idx = slot_b - 1 if (slot_b > slot_a and len(ingredient_inv) < total_slots) else slot_b
        try:
            second = remove_from_slot(ingredient_inv, second_idx, 1)
        except Exception:
            add_item(ingredient_inv, first["name"], 1, MAX_INGREDIENT_SLOTS, MAX_INGREDIENT_STACK)
            raise

        # 35% шанс невдалої реакції (вибух котла).
        if random.random() < 0.35:
            player["hp"] = max(0, player["hp"] - 35)
            raise RuntimeError(
                f"Вибух котла при змішуванні «{first['name']}» і «{second['name']}»! -35 HP."
            )

        potion = random.choice(all_potions)
        try:
            add_item(potion_inv, potion["name"], 1, MAX_POTION_SLOTS, MAX_POTION_STACK)
        except RuntimeError:
            add_item(ingredient_inv, first["name"], 1, MAX_INGREDIENT_SLOTS, MAX_INGREDIENT_STACK)
            add_item(ingredient_inv, second["name"], 1, MAX_INGREDIENT_SLOTS, MAX_INGREDIENT_STACK)
            raise

        return potion
    except (RuntimeError, IndexError, ValueError):
        raise
