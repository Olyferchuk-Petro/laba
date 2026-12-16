"""Демонстрація сторонньої бібліотеки Faker: генерація тестових даних."""

from faker import Faker


def demo_faker() -> None:
    """Генерує та виводить вигаданий профіль користувача з українською локаллю."""
    fake = Faker("uk_UA")
    Faker.seed(42)
    print(f"Ім'я: {fake.name()}")
    print(f"Місто: {fake.city()}")
    print(f"Email: {fake.email()}")
    print(f"Професія: {fake.job()}")
