from math import ceil


def add(bag, item, slots, stack):
    used = sum(ceil(n / stack) for n in bag.values())
    count = bag.get(item, 0)
    # Новий слот потрібен, якщо предмета немає або його стос повний.
    if used == slots and count % stack == 0:
        raise ValueError("Немає вільного слота.")
    bag[item] = count + 1
