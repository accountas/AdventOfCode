
from functools import total_ordering
from operator import add, sub, mul

@total_ordering
class Point:
    __slots__ = ("values",)

    def __init__(self, *values):
        self.values = list(values)

    def __repr__(self):
        return f"Point({', '.join(map(str, self.values))})"

    def __eq__(self, other):
        if isinstance(other, Point):
            return self.values == other.values
        return False

    def __add__(self, other):
        return Point._wrap(list(map(add, self.values, other.values)))

    def __sub__(self, other):
        return Point._wrap(list(map(sub, self.values, other.values)))

    def __mul__(self, other):
        if isinstance(other, Point):
            return Point._wrap(list(map(mul, self.values, other.values)))
        return Point._wrap([a * other for a in self.values])

    def __getitem__(self, idx):
        return self.values[idx]

    def __setitem__(self, idx, value):
        self.values[idx] = value

    def __hash__(self) -> int:
        return hash(tuple(self.values))

    def __lt__(self, other):
        return self.values < other.values

    @classmethod
    def _wrap(cls, values):
        p = cls.__new__(cls)
        p.values = values
        return p

    @staticmethod
    def _make_property(index: int):
        def getter(self):
            return self.values[index]
        def setter(self, value):
            self.values[index] = value
        return property(getter, setter)

    i = _make_property(0)
    j = _make_property(1)
    k = _make_property(2)

    x = _make_property(0)
    y = _make_property(1)
    z = _make_property(2)
