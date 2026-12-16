catalog = [["Xeon E3-1270", 650.0, 3], ["GTX 960", 1800.0, 2], ["RAM 8GB", 350.5, 5]]
cart = []
fmt = lambda p: f"{p:.2f}грн"

while True:
    cmd = input("\n1-Каталог 2-В кошик 3-Видалити 4-Купити 5-Адмін 0-Вихід: ")
    if cmd == "1":
        for i in range(len(catalog)):
            print(f"{i+1}. {catalog[i][0]}: {fmt(catalog[i][1])} ({catalog[i][2]} шт.)")
    elif cmd == "2":
        n = int(input("Номер товару: ")) - 1
        if 0 <= n < len(catalog) and catalog[n][2] > cart.count(catalog[n]):
            cart.append(catalog[n])
            print("Додано!")
    elif cmd == "3":
        for i in range(len(cart)):
            print(f"{i+1}. {cart[i][0]}")
        n = int(input("Номер для видалення: ")) - 1
        if 0 <= n < len(cart):
            cart.pop(n)
            print("Видалено!")
    elif cmd == "4" and cart:
        total = sum(map(lambda x: x[1], cart))
        for item in cart:
            item[2] -= 1
        cart.clear()
        print(f"Куплено! До сплати: {fmt(total)}")
    elif cmd == "5":
        if input("Пароль: ") == "1234":
            for item in catalog:
                print(f"{item[0]}: {item[2]} шт.")
    elif cmd == "0":
        break
