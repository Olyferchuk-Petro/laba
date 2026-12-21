# Ціни в копійках. Код товару однаковий у всіх трьох словниках.
catalog = {
    "N1": {"name": "Блокнот", "cents": 4250},
    "P2": {"name": "Олівець", "cents": 800},
    "G3": {"name": "Гумка", "cents": 805},
    "R4": {"name": "Ручка", "cents": 1550}
}
stock = {"N1": 3, "P2": 5, "G3": 4, "R4": 2}
cart = {}


def money(cents):
    uah, kop = divmod(cents, 100)
    return f"{uah}.{kop:02d}грн"


def show_catalog():
    # lambda бере ціну товару для сортування.
    for code, item in sorted(catalog.items(), key=lambda row: row[1]["cents"]):
        print(code, item["name"], money(item["cents"]))


def add_one(code, stock, cart):
    if code not in stock:
        return "Невідомий код."
    count = cart.get(code, 0)
    if count >= stock[code]:
        return "Більше немає на складі."
    cart[code] = count + 1
    return "Додано одну штуку."


def remove_one(code, cart):
    if code not in cart:
        return "Такого товару в кошику немає."
    cart[code] -= 1
    if cart[code] == 0:
        del cart[code]
    return "Видалено одну штуку."


def show_cart(cart, catalog):
    total = 0
    for code, count in cart.items():
        item = catalog[code]
        cost = item["cents"] * count
        print(code, item["name"], count, "шт.", money(cost))
        total += cost
    print("Разом:", money(total))
    return total


def checkout(cart, stock):
    if not cart:
        return "Кошик порожній."
    # Спочатку перевіряємо весь кошик, потім списуємо товари.
    for code, count in cart.items():
        if count <= 0 or count > stock.get(code, 0):
            return "Перевір кількість товару " + code
    for code, count in cart.items():
        stock[code] -= count
    cart.clear()
    return "Дякуємо за покупку!"


def admin_view(stock, catalog):
    login = input("Логін: ")
    password = input("Пароль: ")
    if login != "admin" or password != "demo":
        print("Неправильний логін або пароль.")
        return
    for code in sorted(stock, key=lambda code: catalog[code]["name"]):
        print(code, catalog[code]["name"], stock[code], "шт.")


while True:
    print("\n1. Каталог    2. Додати    3. Видалити    4. Кошик")
    print("5. Купити     6. Адміністратор    0. Вихід")
    action = input("Обери дію: ").strip()

    if action == "0":
        break
    elif action == "1":
        show_catalog()
    elif action == "2":
        code = input("Код товару: ").strip().upper()
        print(add_one(code, stock, cart))
    elif action == "3":
        code = input("Код товару: ").strip().upper()
        print(remove_one(code, cart))
    elif action == "4":
        show_cart(cart, catalog)
    elif action == "5":
        show_cart(cart, catalog)
        if cart and input("Підтвердити покупку? (так/ні): ").strip().lower() != "так":
            print("Покупку скасовано. Товари залишилися в кошику.")
        else:
            print(checkout(cart, stock))
    elif action == "6":
        admin_view(stock, catalog)
    else:
        print("Введи цифру від 0 до 6.")
