import pytest

from qnumber.core import *
from qnumber.utils import *


def test_add():
    assert QNumber("1") + QNumber("1") == QNumber("2")
    assert QNumber("-1.5") + QNumber("3/2") == QNumber("0")
    assert QNumber("22/7") + QNumber("18/21") == QNumber("4")
    assert QNumber("1*10^5") + QNumber("5*10^4") == QNumber("150000")


def test_sub():
    assert QNumber("5/15") - QNumber("1/3") == QNumber("0")
    assert QNumber("3.1415") - QNumber("0.1415") == QNumber("3")
    assert QNumber("9.5*10^3") - QNumber("4.5*10^3") == QNumber("5000")
    assert QNumber("-3/5") - QNumber("-0.2") == QNumber("-0.4")


def test_mul():
    assert QNumber("1/3") * QNumber("3") == QNumber("1")
    assert QNumber("-72/24") * QNumber("20/-5") == QNumber("12")
    assert QNumber("19/7") * QNumber("0") == QNumber("0")
    assert QNumber("1") * QNumber("-1") == QNumber("-1")


def test_div():
    assert QNumber("0.2") / QNumber("-0.1") == QNumber("-2")
    assert QNumber("6*10^3") / QNumber("-3*10^-2") == QNumber("-200000")
    assert QNumber("2/3") / QNumber("4/6") == QNumber("1")
    with pytest.raises(ZeroDivisionError):
        _ = QNumber("1") / QNumber("0")


def test_pow():
    assert QNumber("-1/4") ** QNumber("-3") == QNumber("-64")
    assert QNumber("0") ** QNumber("0") == QNumber("1")
    with pytest.raises(ZeroDivisionError):
        _ = QNumber("0") ** QNumber("-1")
    with pytest.raises(NotIntegerError):
        _ = QNumber("9") ** QNumber("2.5")


def test_root():
    assert QNumber("-64").cbrt() == QNumber("-4")
    with pytest.raises(ZeroDivisionError):
        _ = QNumber("-25*10^2").root(0)
    with pytest.raises(NegativeRootError):
        _ = QNumber("-25*10^2").sqrt()
    with pytest.raises(NotIntegerError):
        _ = QNumber("243").root(2.5) # type: ignore


def test_factorial():
    assert QNumber("5").factorial() == QNumber("120")
    assert QNumber("120").inverse_factorial() == QNumber("5")
    with pytest.raises(FactorialError):
        _ = QNumber("-3/2").factorial()
    with pytest.raises(InverseFactorialError):
        _ = QNumber("119").inverse_factorial()


def test_fibonacci():
    assert QNumber("5").fibonacci() == QNumber("8")
    assert QNumber("6").fibonacci() == QNumber("13")
    assert QNumber("1").fibonacci() == QNumber("1")
    with pytest.raises(NotNaturalError):
        _ = QNumber("-6").fibonacci()


def test_comparing():
    assert QNumber("7") > QNumber("48/8")
    assert QNumber("2*10^-2") < QNumber("3.14")
    assert QNumber("1/7") <= QNumber("1/7")
    assert QNumber("3/-5") == QNumber("-3/5")
    assert QNumber("9*10^3") >= QNumber("9*10^3")
    assert QNumber("1*10^6") > QNumber("15*10^3")
    assert QNumber("2.72") != QNumber("271/100")


def test_qsum():
    assert qsum([QNumber("-10.5"), QNumber("3/2"), QNumber("5*10^2")]) == QNumber("491")
    assert qsum([QNumber("-6"), QNumber("2"), QNumber("4")]) == QNumber("0")
    with pytest.raises(NotRationalError):
        assert qsum([QNumber("Pi"), QNumber("e"), QNumber("Sqrt of 2")])


def test_qprod():
    assert qprod([QNumber("2"), QNumber("0.5"), QNumber("50*10^-1")]) == QNumber("5")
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


def test_vector_coordinates():
    assert get_vector_coordinates([QNumber('0'), QNumber('0')], [QNumber('3'), QNumber('4')]) == [QNumber('3'), QNumber('4')]
    with pytest.raises(NotRationalError):
        assert get_vector_coordinates(['CALCULATE THIS VECTOR FOR ME!'], ['So the first point A is...']) # type: ignore
    with pytest.raises(VectorDimensionError):
        assert get_vector_coordinates([QNumber('0')], [QNumber('3'), QNumber('4'), QNumber('5')])


def test_vector_magnitude():
    assert get_vector_magnitude([QNumber("3"), QNumber("4"), QNumber("12")]) == QNumber("13")
    with pytest.raises(NotRationalError):
        assert get_vector_magnitude(["CALCULATE THE VEC..."]) # type: ignore


def test_vector_dot_product():
    assert get_vector_dot_product([QNumber('8'), QNumber('10')], [QNumber('-5'), QNumber('-6')]) == QNumber("-100")
    with pytest.raises(NotRationalError):
        assert get_vector_dot_product(['So the first vector is eight and ten!'], ['And the second one is...']) # type: ignore
    with pytest.raises(VectorDimensionError):
        assert get_vector_dot_product([QNumber('13'), QNumber('9')], [QNumber('-4')])


def test_vector_angle_cosinus():
    assert get_vector_angle_cosinus(QNumber('9'), QNumber('18'), QNumber('0')) == QNumber("0")
    with pytest.raises(NotRationalError):
        assert get_vector_angle_cosinus('I think the first value is four...', 'I am not scientist, but the probability is...', QNumber('0.5')) # type: ignore
    with pytest.raises(VectorMagnitudeError):
        assert get_vector_angle_cosinus(QNumber('-5'), QNumber('-10'), QNumber('0.707'))
    with pytest.raises(ZeroDivisionError):
        assert get_vector_angle_cosinus(QNumber('5'), QNumber('0'), QNumber('0.65'))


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

