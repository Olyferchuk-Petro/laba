"""Демонстрація сторонньої бібліотеки beautifulsoup4: парсинг HTML."""

from bs4 import BeautifulSoup


def demo_beautifulsoup() -> None:
    """Розбирає HTML-фрагмент та дістає заголовок і посилання."""
    html = """
    <html>
      <head><title>Лабораторна робота 4</title></head>
      <body>
        <ul>
          <li><a href="https://docs.python.org">Документація Python</a></li>
          <li><a href="https://pypi.org">Каталог PyPI</a></li>
        </ul>
      </body>
    </html>
    """
    soup = BeautifulSoup(html, "html.parser")
    print(f"Заголовок сторінки: {soup.title.string}")
    for link in soup.find_all("a"):
        print(f"Посилання: {link.get_text()} -> {link.get('href')}")
