import argparse
import sys
from pathlib import Path

import tomli_w
from lark import Lark, Transformer
from lark.exceptions import LarkError


GRAMMAR_PATH = Path(__file__).with_name("grammar.lark")

parser = Lark(
    GRAMMAR_PATH.read_text(encoding="utf-8"),
    parser="lalr",
    maybe_placeholders=False
)


class ConfigTransformer(Transformer):
    """Преобразование конструкций конфигурационного языка."""

    def __init__(self):
        """Хранилище констант."""
        super().__init__()
        self.constants = {}

    def number(self, items):
        """Преобразование числа."""
        return int(items[0])

    def string(self, items):
        """Преобразование строки."""
        return str(items[0])[1:-1]

    def array(self, items):
        """Формирование массива."""
        return list(items)

    def declaration(self, items):
        """Объявление константы."""
        name = str(items[0])
        if name in self.constants:
            raise ValueError(f"Повторное объявление: {name}")
        self.constants[name] = items[1]

    def reference(self, items):
        """Получение значения константы."""
        name = str(items[0])
        if name not in self.constants:
            raise ValueError(f"Неизвестная константа: {name}")
        return self.constants[name]

    def add(self, items):
        """Сложение чисел."""
        self.check_numbers(items)
        return items[0] + items[1]

    def power(self, items):
        """Возведение в степень."""
        self.check_numbers(items)
        return pow(items[0], items[1])

    def check_numbers(self, items):
        """Проверка типов операндов."""
        if not all(isinstance(item, (int, float)) for item in items):
            raise ValueError("Операнды должны быть числами")

    def start(self, items):
        """Возвращение всех констант."""
        return self.constants


def convert(text):
    """Преобразование конфигурации в TOML."""
    tree = parser.parse(text)
    data = ConfigTransformer().transform(tree)
    return tomli_w.dumps(data)


def main():
    """Запуск инструмента командной строки."""
    cli = argparse.ArgumentParser()
    cli.add_argument("-i", "--input", required=True)
    args = cli.parse_args()

    try:
        text = Path(args.input).read_text(encoding="utf-8")
        print(convert(text), end="")
    except (OSError, LarkError, ValueError, TypeError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())