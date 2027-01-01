import pytest

from qnumber.core import *


def test_qsum():
    assert qsum([]) == QNumber("0")
    assert qsum([QNumber("-10.5"), QNumber("3/2"), QNumber("5e2")]) == QNumber("491")
    assert qsum([QNumber("-6"), QNumber("2"), QNumber("4")]) == QNumber("0")
    with pytest.raises(NotRationalError):
        assert qsum([QNumber("Pi"), QNumber("e"), QNumber("Sqrt of 2")])


def test_qprod():
    assert qprod([]) == QNumber("1")
    assert qprod([QNumber("2"), QNumber("0.5"), QNumber("50e-1")]) == QNumber("5")
    assert qprod([QNumber("1"), QNumber("0"), QNumber("3")]) == QNumber("0")
    with pytest.raises(NotRationalError):
        assert qprod([QNumber("Pi"), QNumber("e"), QNumber("Sqrt of 2")])


def test_solve_quadratic_equation():
    assert solve_quadratic_equation(QNumber("1"), QNumber("5"), QNumber("-6")) == [QNumber("-6"), QNumber("1")]
    assert solve_quadratic_equation(QNumber("25"), QNumber("-5")) == [QNumber('0'), QNumber('1/5')]
    assert solve_quadratic_equation(QNumber("16")) == [QNumber("0"), QNumber("0")]
    with pytest.raises(ZeroDivisionError):
        assert solve_quadratic_equation(QNumber("0"))
    with pytest.raises(NotRationalError):
        assert solve_quadratic_equation(QNumber("SOLVE THIS"))


def test_expected_value():
    assert get_expected_value([QNumber('4'), QNumber('10')], [QNumber('0.75'), QNumber('0.25')]) == QNumber("5.5")
    with pytest.raises(NotRationalError):
        assert get_expected_value(['I think the first value is four...'], ['I am not scientist, but the probability is...']) # type: ignore
    with pytest.raises(VectorDimensionError):
        assert get_expected_value([QNumber('2'), QNumber('-3')], [QNumber('0.5')])
    with pytest.raises(ProbabilityError):
        assert get_expected_value([QNumber('13'), QNumber('9')], [QNumber('-4'), QNumber('100')])
    with pytest.raises(ProbabilityError):
        assert get_expected_value([QNumber('-11'), QNumber('19')], [QNumber('0.2'), QNumber('0.3')])


def test_dispersion():
    assert get_dispersion([QNumber("2"), QNumber("-8"), QNumber("14")], [QNumber("0.25"), QNumber("0.5"), QNumber("0.25")]) == QNumber("82")
    with pytest.raises(NotRationalError):
        assert get_dispersion(['I have to calculate the expected value...'], ['IT IS SO HARD...']) # type: ignore
    with pytest.raises(VectorDimensionError):
        assert get_dispersion([QNumber('-19'), QNumber('13')], [QNumber('0.3')])
    with pytest.raises(ProbabilityError):
        assert get_dispersion([QNumber('8'), QNumber('5')], [QNumber('-10'), QNumber('2')])
    with pytest.raises(ProbabilityError):
        assert get_dispersion([QNumber('-15'), QNumber('12')], [QNumber('0.45'), QNumber('0.15')])


def test_binomial_coefficient():
    assert get_binomial_coefficient(QNumber("5"), QNumber("3")) == QNumber("10")
    with pytest.raises(NotRationalError):
        assert get_binomial_coefficient(2.71, 3.14) # type: ignore
    with pytest.raises(FactorialError):
        assert get_binomial_coefficient(QNumber("2/3"), QNumber("9/7"))


def test_bernoulli_probability():
    assert get_bernoulli_probability(QNumber("5"), QNumber("3"), p=QNumber("1/6")) == QNumber("125/3888")
    assert get_bernoulli_probability(QNumber("5"), QNumber("3"), q=QNumber("5/6")) == QNumber("125/3888")
    assert get_bernoulli_probability(QNumber("5"), QNumber("3"), p=QNumber("1/6"), q=QNumber("5/6")) == QNumber("125/3888")
    with pytest.raises(NotEnoughData):
        assert get_bernoulli_probability(QNumber("5"), QNumber("3"))
    with pytest.raises(NotRationalError):
        assert get_bernoulli_probability("Three", "Four", p="Five") # type: ignore
    with pytest.raises(FactorialError):
        assert get_bernoulli_probability(QNumber("-1"), QNumber("-5"), p=QNumber("0.3"))
    with pytest.raises(ProbabilityError):
        assert get_bernoulli_probability(QNumber("3"), QNumber("3"), p=QNumber("-9"))
        assert get_bernoulli_probability(QNumber("3"), QNumber("3"), q=QNumber("-9"))
        assert get_bernoulli_probability(QNumber("3"), QNumber("3"), p=QNumber("0.5"), q=QNumber("0.6"))
