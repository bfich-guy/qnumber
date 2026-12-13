import pytest

from qnumber.core import *
from qnumber.vector import *
from qnumber.utils import *


def test_add():
    assert Vector([QNumber("1"), QNumber("-2")]) + Vector([QNumber("3"), QNumber("-4")]) == Vector([QNumber('4'), QNumber('-6')])
    assert Vector() + Vector() == Vector()
    with pytest.raises(NotVectorError):
        assert Vector("{3, 2/3, 5}") + Vector((QNumber("4/5"), QNumber("1/3"), QNumber("0.2"))) # type: ignore
    with pytest.raises(VectorDimensionError):
        assert Vector([QNumber("0")]) + Vector([QNumber("1/7"), QNumber("5/9")])


def test_sub():
    assert Vector([QNumber("5"), QNumber("7")]) - Vector([QNumber("3"), QNumber("6")]) == Vector([QNumber('2'), QNumber('1')])
    assert Vector() - Vector() == Vector()
    with pytest.raises(NotVectorError):
        assert Vector({"Calculate this ->": [-1, 0, 1]}) - Vector("AND ALSO THIS: three, four and the...") # type: ignore
    with pytest.raises(VectorDimensionError):
        assert Vector([QNumber("0"), QNumber("3"), QNumber("9")]) - Vector([QNumber("4/3"), QNumber("2/7")])


def test_matmul():
    assert Vector([QNumber("2/3"), QNumber("-4/7")]) @ Vector([QNumber("3"), QNumber("7")]) == QNumber("-2")
    assert Vector() @ Vector() == QNumber("0")
    with pytest.raises(NotVectorError):
        assert Vector({"So multiply this, please, FOR ME!": [3.14, 2.71, 1.618]}) @ Vector("and find the dot...") # type: ignore
    with pytest.raises(VectorDimensionError):
        assert Vector([]) @ Vector([QNumber("4/3")])


def test_mul():
    assert Vector([QNumber("1/6"), QNumber("-5/6")]) * (QNumber("6")) == Vector([QNumber("1"), QNumber("-5")])
    assert Vector() * (QNumber("-5")) == Vector()
    with pytest.raises(NotVectorError):
        assert Vector({"So multiply this, please, FOR ME!": [3.14, 2.71, 1.618]}) * QNumber("10") # type: ignore


def test_magnitude():
    assert Vector([QNumber("3"), QNumber("4"), QNumber("12")]).magnitude() == QNumber("13")
    assert Vector().magnitude() == QNumber("0")
