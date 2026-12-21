def sell(bottles):
    money = sum(bottles.values()) * 3
    bottles.clear()
    return money
