from pathlib import Path

from lark import Lark, Transformer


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
        return items[0] + items[1]

    def power(self, items):
        """Возведение в степень."""
        return pow(items[0], items[1])

    def start(self, items):
        """Возвращение всех констант."""
        return self.constants