# Каталог: назва -> [ціна, залишок]
catalog = {
    "Xeon E3-1270": [650.0, 3],
    "GTX 960": [1800.0, 2],
    "RAM 8GB": [350.5, 5],
}
cart = []  # Кошик (список назв товарів)

# Лямбда для форматування ціни у вигляді ххх.ххгрн
fmt_price = lambda p: f"{p:.2f}грн"


def show_catalog():
    print("\n--- КАТАЛОГ ---")
    for name, info in catalog.items():
        print(f"{name}: {fmt_price(info[0])} (в наявності: {info[1]})")


def add_to_cart():
    item = input("Введіть назву товару: ")
    if item in catalog and catalog[item][1] > cart.count(item):
        cart.append(item)
        print("Додано в кошик.")
    else:
        print("Товару немає або недостатньо на складі.")


def remove_from_cart():
    item = input("Що видалити з кошика: ")
    if item in cart:
        cart.remove(item)
        print("Видалено.")
    else:
        print("Такого товару немає в кошику.")


def buy():
    if not cart:
        print("Кошик порожній!")
        return

    total = sum(map(lambda x: catalog[x][0], cart))
    for item in cart:
        info = catalog.get(item)
        catalog.update({item: [info[0], info[1] - 1]})

    cart.clear()
    print(f"Куплено! До сплати: {fmt_price(total)}")


def admin_panel():
    if input("Пароль адміна: ") == "1234":
        print("\n--- ЗАЛИШКИ НА СКЛАДІ ---")
        for k in catalog.keys():
            print(f"{k}: {catalog[k][1]} шт.")
    else:
        print("Невірний пароль.")


def main():
    while True:
        print("\n1-Каталог | 2-В кошик | 3-Видалити | 4-Купити | 5-Адмін | 0-Вихід")
        choice = input("Вибір: ")

        if choice == "1":
            show_catalog()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            remove_from_cart()
        elif choice == "4":
            buy()
        elif choice == "5":
            admin_panel()
        elif choice == "0":
            break
        else:
            print("Невідома команда.")


if __name__ == "__main__":
    main()
