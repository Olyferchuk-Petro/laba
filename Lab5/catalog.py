# 40 долин по 5 видів сировини = 200 інгредієнтів.
names = {}
for i in range(1, 41):
    for kind in ["Листок", "Пилок", "Корінь", "Кристал", "Насіння"]:
        names[len(names) + 1] = f"{kind} з долини {i}"

potions = {i: f"Еліксир №{i}" for i in range(1, 51)}
