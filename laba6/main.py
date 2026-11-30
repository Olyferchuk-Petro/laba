from decorators import wrap_in_p


@wrap_in_p
def get_greeting(name):
    return f"Привіт, {name}! Це текст для HTML."


if __name__ == "__main__":
    output = get_greeting("Тарас")
    print(output)