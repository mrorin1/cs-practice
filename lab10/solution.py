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
    result = np.array(matrix, dtype=float).copy()
    result[row_start:row_stop, column_start:column_stop] = value
    return result.tolist()


def matrix_vector_product(
    matrix: list[list[float]], vector: list[float]
) -> list[float]:
    """Умножает матрицу на вектор через оператор @."""
    return (np.array(matrix) @ np.array(vector)).tolist()


def matrix_multiply(
    left: list[list[float]], right: list[list[float]]
) -> list[list[float]]:
    """Матричное произведение left @ right как список списков."""
    return (np.array(left) @ np.array(right)).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    """Транспонированная матрица: строки становятся столбцами."""
    return np.array(matrix).T.tolist()


def solve_system(
    matrix: list[list[float]], vector: list[float]
) -> list[float]:
    """Решает систему matrix @ x = vector через np.linalg.solve."""
    solution = np.linalg.solve(
        np.array(matrix, dtype=float), np.array(vector, dtype=float)
    )
    return np.round(solution, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    """Усредняет последнюю ось тензора, например RGB-каналы изображения."""
    return np.array(tensor).mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    """Евклидово расстояние между двумя точками-векторами."""
    difference = np.array(first, dtype=float) - np.array(second, dtype=float)
    return round(float(np.linalg.norm(difference)), 6)
