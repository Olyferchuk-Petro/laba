from faker import Faker


def run():
    return Faker("uk_UA").first_name()
