"""Тести базових потоків, take/drop, вікон та accumulate."""

import operator
from itertools import accumulate, count, islice, starmap

import pytest

from lab05.streams import drop, fib_stream, naturals, sliding_window, take


def test_fib_first_10() -> None:
    assert take(10, fib_stream()) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_fib_drop_then_take() -> None:
    assert take(8, drop(5, fib_stream())) == [5, 8, 13, 21, 34, 55, 89, 144]


def test_take_advances_iterator() -> None:
    xs = count(1)
    assert take(5, xs) == [1, 2, 3, 4, 5]
    assert take(3, xs) == [6, 7, 8]


def test_take_drop_edge_cases() -> None:
    assert take(0, naturals()) == []
    assert take(3, []) == []
    assert take(5, [1, 2]) == [1, 2]
    assert list(islice(drop(10, count(0)), 3)) == [10, 11, 12]
    with pytest.raises(ValueError):
        take(-1, [1])
    with pytest.raises(ValueError):
        drop(-1, [1])


def test_sliding_window_basic_and_edges() -> None:
    assert list(sliding_window([1, 2, 3, 4], 3)) == [(1, 2, 3), (2, 3, 4)]
    assert list(sliding_window([1, 2], 3)) == []
    assert list(sliding_window([], 2)) == []
    assert list(sliding_window([1, 2, 3], 1)) == [(1,), (2,), (3,)]


def test_sliding_window_invalid_k() -> None:
    with pytest.raises(ValueError):
        sliding_window([1, 2, 3], 0)
    with pytest.raises(ValueError):
        sliding_window([1, 2, 3], -2)


def test_window_sums_on_infinite_stream() -> None:
    sums = starmap(lambda *w: sum(w), sliding_window(naturals(), 3))
    assert take(5, sums) == [6, 9, 12, 15, 18]


def test_accumulate() -> None:
    assert list(accumulate([1, 2, 3, 4])) == [1, 3, 6, 10]
    assert list(accumulate([1, 2, 3, 4], operator.mul)) == [1, 2, 6, 24]
