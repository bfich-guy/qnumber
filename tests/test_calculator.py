import pytest

from qnumber.core import *


def test_two_operand_calculator():
    calculator = TwoOperandCalculator()
    assert calculator.calculate() == QNumber("0")

    calculator.add(QNumber("1/3"), QNumber("2/3"), "+")
    assert calculator.calculate() == QNumber("1")

    calculator.add(QNumber("4"), QNumber("5e0"), "2√")
    assert calculator.calculate() == QNumber("2")

    calculator.add(QNumber("64"), QNumber("1/10"), "3√")
    assert calculator.calculate() == QNumber("4")

    calculator.add(QNumber("4"), QNumber("7.5"), "!")
    assert calculator.calculate() == QNumber("24")

    calculator.add(QNumber("24"), QNumber("7.5"), "?")
    assert calculator.calculate() == QNumber("4")

    calculator.add(QNumber("5"), QNumber("17/5"), "F")
    assert calculator.calculate() == QNumber("8")

    with pytest.raises(CalculatorError):
        assert calculator.add(1, "+", 1) #type: ignore
        assert calculator.add(QNumber("30"), QNumber("40"), "PLUS")

    with pytest.raises(ZeroDivisionError):
        calculator.add(QNumber("1"), QNumber("0"), "/")
        assert calculator.calculate()

    with pytest.raises(NegativeRootError):
        calculator.add(QNumber("-4"), QNumber("0"), "2√")
        assert calculator.calculate()

    with pytest.raises(FactorialError):
        calculator.add(QNumber("-6"), QNumber("0"), "!")
        assert calculator.calculate()

    with pytest.raises(InverseFactorialError):
        calculator.add(QNumber("25"), QNumber("0"), "?")
        assert calculator.calculate()

    with pytest.raises(NotNaturalError):
        calculator.add(QNumber("-9/4"), QNumber("0"), "F")
        assert calculator.calculate()


def test_fraction_calculator():
    calculator = FractionCalculator()
    assert calculator.calculate() == QNumber("1")

    calculator.add(
        [QNumber("3"), QNumber("4"), QNumber("5")], 
        [QNumber("6"), QNumber("8"), QNumber("10")],    
    )
    assert calculator.calculate() == QNumber("0.125")

    with pytest.raises(CalculatorError):
        calculator.add(
            ("Numerator", True, None, 1), #type: ignore
            ("Denominator", 3, False, None), #type: ignore
        )
        assert calculator.calculate()

    with pytest.raises(ZeroDivisionError):
        calculator.add(
            [QNumber("-5"), QNumber("8"), QNumber("-2")], 
            [QNumber("0"), QNumber("0"), QNumber("0")],    
        )
        assert calculator.calculate()
