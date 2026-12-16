"""Демонстрація сторонньої бібліотеки PyYAML: серіалізація та десеріалізація YAML."""

import yaml


def demo_pyyaml() -> None:
    """Перетворює словник у формат YAML та зчитує його назад у Python-об'єкт."""
    project_info = {
        "lab": 4,
        "topic": "Сторонні та вбудовані бібліотеки Python",
        "libraries": {"external": 10, "builtin": 5},
    }
    yaml_text = yaml.safe_dump(project_info, allow_unicode=True, sort_keys=False)
    parsed = yaml.safe_load(yaml_text)
    print("Згенерований YAML:")
    print(yaml_text.strip())
    print(f"Прочитано назад (тема): {parsed['topic']}")
