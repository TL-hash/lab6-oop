import pytest
from lab6_oop.tasks.task2 import Range


def test_range_creation():
    r = Range(1, 5)
    assert r.start == 1
    assert r.end == 5


def test_range_validation():
    with pytest.raises(ValueError, match="должно быть меньше"):
        Range(10, 3)
    with pytest.raises(ValueError):
        Range(5, 5)


def test_range_equality():
    assert Range(1, 5) == Range(1, 5)
    assert Range(1, 5) != Range(2, 8)


def test_range_ordering():
    r1 = Range(1, 5)
    r2 = Range(2, 8)
    assert r1 < r2
    assert r1 <= r2
    assert r2 > r1
    assert r2 >= r1
    assert not (r1 > r2)


def test_range_sorting():
    ranges = [Range(3, 9), Range(1, 5), Range(2, 4)]
    sorted_ranges = sorted(ranges)
    assert [(r.start, r.end) for r in sorted_ranges] == [(1, 5), (2, 4), (3, 9)]


def test_range_different_types():
    r_int = Range(1, 5)
    r_float = Range(0.5, 2.5)
    r_str = Range("a", "f")

    assert r_int.start < r_int.end
    assert r_float.start < r_float.end
    assert r_str.start < r_str.end


def test_range_str():
    r = Range(1, 5)
    assert "Range" in repr(r)
    assert "1" in str(r)
    assert "5" in str(r)