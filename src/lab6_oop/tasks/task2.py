#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Задание 2 (Вариант 7).

Интервальный контейнер.

Создайте Range(Generic[T]) с полями start: T и end: T.

В __post_init__ проверяйте, что start < end.

Используйте order=True, чтобы контейнер можно было сравнивать.
"""

from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass(order=True)
class Range(Generic[T]):
    start: T
    end: T

    def __post_init__(self) -> None:
        if not self.start < self.end:
            raise ValueError(
                f"Начало {self.start} должно быть меньше конца {self.end}")


if __name__ == '__main__':
    r1: Range[int] = Range(1, 5)
    r2: Range[int] = Range(2, 8)
    r3: Range[float] = Range(0.5, 2.5)
    r4: Range[str] = Range("a", "f")
    print(r1)
    print(r2)
    print(r3)
    print(r4)
    print()

    print("r1 == Range(1, 5):", r1 == Range(1, 5))
    print("r1 == r2:", r1 == r2)
    print("r1 < r2:", r1 < r2)
    print("r1 > r2:", r1 > r2)
    print()

    ranges = [Range(3, 9), Range(1, 5), Range(2, 4)]
    print("До сортировки:", ranges)
    print("После сортировки:", sorted(ranges))
    print()

    try:
        bad = Range(10, 3)
        print(bad)
    except ValueError as error:
        print("Ошибка:", error)
