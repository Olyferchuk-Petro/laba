from math import ceil
from catalog import potions
from inventory import add


def brew(bag, bottles, code):
    if code not in bag:
        raise ValueError("Немає такого інгредієнта.")
    potion = potions[ceil(code / 4)]  # 1–4 дають перше зілля, 5–8 друге
    add(bottles, potion, 10, 10)
    bag[code] -= 1
    if bag[code] == 0:
        del bag[code]
