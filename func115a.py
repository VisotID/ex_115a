__author__ = "Высоцкая И.Д."
'Модуль с функциями'

"""Функция для вычисления суммы чисел
Возвращает сумму чисел, тип float"""
def funcSumm(n:int)->float:
    sum:float = 0
    for i in range(1,n+1):
        sum += 1/i
    return sum