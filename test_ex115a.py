__author__ = "Высоцкая И.Д."
'Модуль с тестами'

from func115a import * # подключаем модуль с функцией
import pytest

def test():
    """Функция с тестами"""
    assert funcSumm(3) == pytest.approx(1.83, abs=0.01)
    assert funcSumm(4) == pytest.approx(2.08, abs=0.01)
    assert funcSumm(2) == pytest.approx(1.50, abs=0.01)