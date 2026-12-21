from catalog import names
from rewards import reward
from crafting import brew
from economy import sell

bag = {}
bottles = {}
coins = 0
print("Алхімік! Збери 30 монет за 3 дні, щоб зберегти майстерню.")

for day in range(1, 4):
    print("День", day)
    reward(bag)
    while True:
        for code, count in bag.items():
            print(code, names[code], "×", count)
        print("Зілля:", bottles or "немає")
        try:
            code = int(input("Код для варіння або 0 для завершення дня: "))
        except ValueError:
            print("Введи ціле число.")
            continue
        if code == 0:
            break
        try:
            brew(bag, bottles, code)
        except ValueError as error:
            print(error)

    answer = input("Продати всі зілля по 3 монети? (так/ні): ").strip().lower()
    while answer not in ("так", "ні"):
        answer = input("Введи так або ні: ").strip().lower()
    if answer == "так":
        coins += sell(bottles)
    print("Монети:", coins)
    if coins >= 30:
        print("Перемога! Майстерня твоя.")
        break
else:
    print("Поразка. Гільдія забрала майстерню.")
