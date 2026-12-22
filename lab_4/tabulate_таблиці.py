from tabulate import tabulate


def run():
    rows = [["Хліб", 30], ["Молоко", 45]]
    return "\n" + tabulate(rows, headers=["Товар", "Ціна"])
