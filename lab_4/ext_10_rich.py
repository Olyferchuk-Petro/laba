"""Демонстрація сторонньої бібліотеки rich: стилізовані панелі та дерева в консолі."""

from rich.console import Console
from rich.panel import Panel
from rich.tree import Tree


def demo_rich() -> None:
    """Виводить структуроване дерево та панель оформлення за допомогою rich."""
    console = Console()
    tree = Tree("[bold cyan]lab_4[/bold cyan]")
    tree.add("[green]main.py[/green] (точка входу)")
    tree.add("[yellow]ext_01..ext_10[/yellow] (10 сторонніх бібліотек)")
    tree.add("[magenta]builtin_01..builtin_05[/magenta] (5 вбудованих бібліотек)")

    console.print(Panel(tree, title="Структура проєкту", border_style="bright_blue"))
