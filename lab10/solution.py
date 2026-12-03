"""Практика 10: матрицы, тензоры и линейная алгебра в NumPy.

Все функции принимают обычные списки и возвращают обычные списки или числа.
"""

import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    """Таблица формы (rows, columns) из чисел от 0 по порядку."""
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]:
    """Прямоугольный фрагмент матрицы обычным срезом."""
    return np.array(matrix)[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    """Заменяет прямоугольный срез на value в независимой копии матрицы."""
    result = np.array(matrix).copy()
    result[row_start:row_stop, column_start:column_stop] = value
    return result.tolist()


def matrix_vector_product(
    matrix: list[list[float]], vector: list[float]
) -> list[float]:
    """Умножает матрицу на вектор через оператор @."""
    return (np.array(matrix) @ np.array(vector)).tolist()

