import random
from catalog import names
from inventory import add


def reward(bag):
    for i in range(5):
        code = random.randint(1, len(names))
        add(bag, code, 25, 25)
