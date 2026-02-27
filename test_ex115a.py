__author__ = "Высоцкая И.Д."
'Модуль с тестами'

from func115a import * # подключаем модуль с функцией

"""Функция с тестами"""
def test():
    assert abs(funcSumm(3) - 1.83) <= 0.001
    assert abs(funcSumm(4) - 2.08) <= 0.001
    assert abs(funcSumm(2) - 1.50) <= 0.001