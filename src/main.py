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

    def number(self, items):
        """Преобразование числа."""
        return int(items[0])

    def string(self, items):
        """Преобразование строки."""
        return str(items[0])[1:-1]

    def array(self, items):
        """Формирование массива."""
        return list(items)