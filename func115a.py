__author__ = "Высоцкая И.Д."
'Модуль с функциями'

def funcSumm(n:int)->float:
    """Функция для вычисления суммы чисел
    Возвращает сумму чисел, тип float"""
    sum:float = 0
    for i in range(1,n+1):
        sum += 1/i
    return sum