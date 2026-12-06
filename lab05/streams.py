"""Ліниві потоки: генератори та itertools (варіант 5: рухоме середнє температур)."""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable, Iterator
from itertools import accumulate, count, dropwhile, islice, takewhile
from typing import TypeVar

T = TypeVar("T")


def fib_stream() -> Iterator[int]:
    """Нескінченний потік Фібоначчі."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def naturals(start: int = 1) -> Iterator[int]:
    """Нескінченний потік натуральних чисел."""
    yield from count(start)


def take(n: int, it: Iterable[T]) -> list[T]:
    """Бере перші n елементів."""
    if n < 0:
        raise ValueError("n не може бути від'ємним")
    return list(islice(it, n))


def drop(n: int, it: Iterable[T]) -> Iterator[T]:
    """Пропускає перші n елементів і повертає ітератор."""
    if n < 0:
        raise ValueError("n не може бути від'ємним")
    iterator = iter(it)
    next(islice(iterator, n, n), None)
    return iterator


def sliding_window(it: Iterable[T], k: int) -> Iterator[tuple[T, ...]]:
    """Ліниві ковзні вікна розміру k без матеріалізації джерела."""
    if k <= 0:
        raise ValueError("k має бути додатним")
    return _windows(iter(it), k)


def _windows(it: Iterator[T], k: int) -> Iterator[tuple[T, ...]]:
    dq: deque[T] = deque(maxlen=k)
    for x in islice(it, k):
        dq.append(x)
    if len(dq) < k:
        return
    yield tuple(dq)
    for x in it:
        dq.append(x)
        yield tuple(dq)


def moving_average(it: Iterable[float], k: int) -> Iterator[float]:
    """Ліниве рухоме середнє з вікном k."""
    return (sum(window) / k for window in sliding_window(it, k))


def first_exceeding(
    readings: Iterable[float], k: int, threshold: float, n: int
) -> list[float]:
    """Перші n рухомих середніх, що перевищують поріг."""
    averages = moving_average(readings, k)
    return take(n, (avg for avg in averages if avg > threshold))


def first_hot_period(
    readings: Iterable[float], k: int, threshold: float
) -> list[float]:
    """Перший неперервний відрізок середніх, що перевищують поріг."""
    averages = moving_average(readings, k)
    skipped = dropwhile(lambda avg: avg <= threshold, averages)
    return list(takewhile(lambda avg: avg > threshold, skipped))


def running_max(readings: Iterable[float]) -> Iterator[float]:
    """Максимум температури на кожному кроці (префіксний максимум)."""
    return accumulate(readings, max)
