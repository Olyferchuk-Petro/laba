"""Робота з інвентарями: обмежені слоти та стаки (10x10 зілля і 25x25 інгредієнти)."""


def add_item(
    inventory: list[dict],
    name: str,
    amount: int,
    max_slots: int,
    max_stack: int,
) -> None:
    """Додає предмет у вільний стек або новий слот; при переповненні викликає помилку."""
    try:
        if amount <= 0:
            raise ValueError("Кількість має бути більшою за 0.")

        free_in_stacks = sum(
            max_stack - slot["qty"]
            for slot in inventory
            if slot["name"] == name and slot["qty"] < max_stack
        )
        free_slots_space = (max_slots - len(inventory)) * max_stack
        if free_in_stacks + free_slots_space < amount:
            raise RuntimeError(
                f"Інвентар переповнений! Зайнято слотів: {len(inventory)}/{max_slots}, "
                f"макс. стек: {max_stack}."
            )

        left = amount
        for slot in inventory:
            if slot["name"] == name and slot["qty"] < max_stack:
                take = min(left, max_stack - slot["qty"])
                slot["qty"] += take
                left -= take
                if left == 0:
                    return

        while left > 0:
            take = min(left, max_stack)
            inventory.append({"name": name, "qty": take})
            left -= take
    except (ValueError, RuntimeError):
        raise


def remove_from_slot(inventory: list[dict], slot_number: int, amount: int) -> dict:
    """Забирає вказану кількість предметів зі слоту (нумерація з 1)."""
    try:
        if not inventory:
            raise RuntimeError("Інвентар порожній.")
        if slot_number < 1 or slot_number > len(inventory):
            raise IndexError(f"Слота №{slot_number} не існує.")
        if amount <= 0:
            raise ValueError("Кількість має бути більшою за 0.")

        slot = inventory[slot_number - 1]
        if slot["qty"] < amount:
            raise ValueError(f"У слоті лише {slot['qty']} шт., а не {amount}.")

        removed_name = slot["name"]
        slot["qty"] -= amount
        if slot["qty"] == 0:
            inventory.pop(slot_number - 1)
        return {"name": removed_name, "qty": amount}
    except (RuntimeError, IndexError, ValueError):
        raise


def remove_by_name(inventory: list[dict], name: str, amount: int = 1) -> None:
    """Забирає задану кількість предмета за назвою."""
    try:
        total = sum(slot["qty"] for slot in inventory if slot["name"] == name)
        if total < amount:
            raise ValueError(f"Недостатньо предмета «{name}».")

        left = amount
        for i in range(len(inventory) - 1, -1, -1):
            if inventory[i]["name"] != name:
                continue
            take = min(left, inventory[i]["qty"])
            inventory[i]["qty"] -= take
            left -= take
            if inventory[i]["qty"] == 0:
                inventory.pop(i)
            if left == 0:
                return
    except ValueError:
        raise


def print_inventory(
    title: str,
    inventory: list[dict],
    max_slots: int,
    max_stack: int,
    groups: dict[str, str] | None = None,
) -> None:
    """Виводить вміст інвентаря зі слотами та розміром стеку."""
    print(f"\n--- {title} ({len(inventory)}/{max_slots} слотів, стек до {max_stack}) ---")
    if not inventory:
        print("  Порожньо.")
        return
    for idx, slot in enumerate(inventory, start=1):
        extra = f" [{groups[slot['name']]}]" if groups and slot["name"] in groups else ""
        print(f"  {idx:2d}. {slot['name']} x{slot['qty']}/{max_stack}{extra}")
