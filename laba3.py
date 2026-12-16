# item: [name, price, stock, in_cart]
products = [
    ["Ноутбук", 33000, 5, 0],
    ["Чайник", 2500, 10, 0],
    ["Планшет", 12999, 7, 0],
    ["Холодильник", 50000, 4, 0],
    ["Телефон", 68000, 3, 0],
]


def show_catalog():
    for i in range(len(products)):
        item = products[i]
        print(i + 1, item[0], item[1], "грн, залишок:", item[2])


def show_cart():
    total = 0
    for item in products:
        if item[3] > 0:
            print(item[0], item[1], "грн,", item[3], "шт.")
            total += item[1] * item[3]
    print("разом:", total, "грн")


def add_to_cart():
    show_catalog()
    item_number = int(input("номер товару: "))
    qty = int(input("кількість: "))
    item = products[item_number - 1]
    if 0 < qty <= item[2] - item[3]:
        item[3] += qty
    else:
        print("неправильна кількість")


def remove_from_cart():
    show_cart()
    item_number = int(input("номер товару з каталогу: "))
    qty = int(input("кількість: "))
    item = products[item_number - 1]
    item[3] = max(0, item[3] - qty)


def checkout():
    show_cart()
    if input("купити? (так/ні): ") == "так":
        for item in products:
            item[2] -= item[3]
            item[3] = 0
        print("покупку здійснено")


def admin():
    login = input("логін: ")
    password = input("пароль: ")
    if login == "boss" and password == "729154":
        for item in products:
            print(item[0], "-", item[2], "шт.")
    else:
        print("неправильний логін або пароль")


while True:
    print("\n1 каталог")
    print("2 додати в кошик")
    print("3 кошик")
    print("4 видалити з кошика")
    print("5 купити")
    print("6 адмін")
    print("0 вийти")
    choice = input("ваш вибір: ")

    if choice == "1":
        show_catalog()
    elif choice == "2":
        add_to_cart()
    elif choice == "3":
        show_cart()
    elif choice == "4":
        remove_from_cart()
    elif choice == "5":
        checkout()
    elif choice == "6":
        admin()
    elif choice == "0":
        break
    else:
        print("невірний вибір")

