import tomllib

import pytest
from lark.exceptions import LarkError

from src.main import convert


def test_numbers():
    """Проверка чисел."""
    result = tomllib.loads(convert("let x = -10 let y = +20"))
    assert result == {"x": -10, "y": 20}


def test_string():
    """Проверка строки."""
    assert tomllib.loads(convert("let x = 'hello'")) == {
        "x": "hello"
    }


def test_array():
    """Проверка массива."""
    assert tomllib.loads(convert("let x = [1; 2; 3]")) == {
        "x": [1, 2, 3]
    }


def test_nested_array():
    """Проверка вложенных массивов."""
    result = tomllib.loads(convert("let x = [[1; 2]; [3; 4]]"))
    assert result == {"x": [[1, 2], [3, 4]]}


def test_empty_array():
    """Проверка пустого массива."""
    assert tomllib.loads(convert("let x = []")) == {"x": []}


def test_add():
    """Проверка сложения и констант."""
    result = tomllib.loads(convert("let x = 10 let y = #(+ x 5)"))
    assert result == {"x": 10, "y": 15}


def test_power():
    """Проверка возведения в степень."""
    assert tomllib.loads(convert("let x = #(pow 2 3)")) == {
        "x": 8
    }


def test_nested_expression():
    """Проверка вложенных вычислений."""
    result = tomllib.loads(convert("let x = #(+ #(pow 2 3) 2)"))
    assert result == {"x": 10}


@pytest.mark.parametrize("text", [
    "let x = [1; 2",
    "let x = 'hello",
    "let 1x = 10",
    "let x = 1.5",
    "let x = [1, 2]",
    "let x = #(+ unknown 1)",
    "let x = 1 let x = 2",
    "let x = #(+ 'a' 'b')",
])
def test_errors(text):
    """Проверка обработки ошибок."""
    with pytest.raises(LarkError):
        convert(text)