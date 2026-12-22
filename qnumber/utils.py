from __future__ import annotations

from qnumber.core import *


#region Utils

def qsum(qnumbers: list[QNumber]) -> QNumber:
    """Returns sum of the QNumber()-s in the given list.
        
    Args:
        qnumbers: the list of QNumber()-s.

    Raises:
        NotRationalError: If the arguments are not QNumber()-s.

    Example:
        >>> print(qsum([QNumber("-10.5"), QNumber("3/2"), QNumber("5*10^2")]))
        '491'

        >>> print(qsum([QNumber("-6"), QNumber("2"), QNumber("4")]))
        '0'

        >>> print(qsum([QNumber("Pi"), QNumber("e"), QNumber("Sqrt of 2")]))
        Traceback (the most recent call)
            ...
        NotRationalError
    """

    qsum = QNumber("0")

    try:
        for qnumber in qnumbers:
            qsum += qnumber

        return qsum
    except (TypeError, AttributeError):
        raise NotRationalError


def qprod(qnumbers: list[QNumber]) -> QNumber:
    """Returns product of the QNumber()-s in the given list.
            
    Args:
        qnumbers: the list of QNumber()-s.

    Raises:
        NotRationalError: If the arguments are not QNumber()-s.

    Example:
        >>> print(qprod([QNumber("2"), QNumber("0.5"), QNumber("50*10^-1")]))
        '5'

        >>> print(qprod([QNumber("1"), QNumber("0"), QNumber("3")]))
        '0'

        >>> print(qprod([QNumber("Pi"), QNumber("e"), QNumber("Sqrt of 2")]))
        Traceback (the most recent call)
            ...
        NotRationalError
    """
    
    qprod = QNumber("1")

    try:
        for qnumber in qnumbers:
            qnumber_is_zero: bool = qnumber == QNumber("0")

            if qnumber_is_zero:
                return QNumber("0")

            qprod *= qnumber

        return qprod
    except (TypeError, AttributeError):
        raise NotRationalError


def solve_quadratic_equation(a: QNumber, b: QNumber = QNumber("0"), c: QNumber = QNumber("0"), root_presicion: int = 2, sign: str | None = None) -> list[QNumber]:
    """Returns quadratic equation roots by using discriminant (D).
    
    Args:
        a: quadratic coefficient.
        b: linear coefficient. Default value is 0.
        c: constant term. Default value is 0.
        root_precision: the precision of the square root (digits after comma) if √D is irrational.
        sign: the string that is the sign for the equation roots.

    Raises:
        NotRationalError: If the arguments are not QNumber()-s.
        ZeroDivisionError: If the quadratic coefficient is zero (since the equation becomes linear).

    Example:
        >>> print(solve_quadratic_equation(QNumber("1"), QNumber("5"), QNumber("-6")))
        [QNumber('-6'), QNumber('1')]

        >>> print(solve_quadratic_equation(QNumber("25"), QNumber("-5")))
        [QNumber('-5'), QNumber('-0.2')]

        >>> print(solve_quadratic_equation(QNumber("16")))
        [QNumber('4')]

        >>> print(solve_quadratic_equation(QNumber("SOLVE"), QNumber("THIS"), QNumber("EQUATION")))
        Traceback (the most recent call)
            ...
        NotRationalError

        >>> print(solve_quadratic_equation(QNumber("2"), QNumber("-3"), QNumber("6")))
        Traceback (the most recent call)
            ...
        ZeroDivisionError

        >>> print(solve_quadratic_equation(QNumber("1"), QNumber("2"), QNumber("-2")))
        Traceback (the most recent call)
            ...
        NegativeRootError
    """

    try:
        D: QNumber = (b ** QNumber("2")) - QNumber("4") * a * c
        D = D.sqrt(root_presicion)

        x1: QNumber = (-b - D) / (QNumber("2") * a)
        x2: QNumber = (-b + D) / (QNumber("2") * a)

        roots: list[QNumber] = [x1, x2]

        roots_map: dict[str | None, list[QNumber]] = {
            None: roots,
            "+": [root for root in roots if root > QNumber("0")],
            "-": [root for root in roots if root < QNumber("0")],
            "+0": [root for root in roots if root >= QNumber("0")],
            "-0": [root for root in roots if root <= QNumber("0")],
        }

        result: list[QNumber] = roots_map.get(sign, roots)
        return result

    except (TypeError, AttributeError):
        raise NotRationalError

#endregion


#region Probability and Stats

def get_expected_value(x: list[QNumber], p: list[QNumber], power: QNumber = QNumber("1")) -> QNumber:
    """Returns the expected value from given x and p.

    Args:
        x: the list of given x which are QNumber()-s.
        p: the list of given p which are QNumber()-s like previous argument but every single probability should be in range 0 <= p <= 1 and the sum of them should be exactly 1.
        power: the QNumber() object that represents the power for the value: value ** power. Default value is 1.
        
    Raises:
        NotRationalError: If the given lists are not list[QNumber] type.
        VectorDimensionError: If the lists have different lengths or some of them has zero elements.
        ProbabilityError: If the total sum of p is not exactly 1 or some probability is not in range 0 <= p <= 1.

    Example:
        >>> print(get_expected_value([QNumber('4'), QNumber('10')], [QNumber('0.75'), QNumber('0.25')]))
        '5.5'

        >>> print(get_expected_value(['I think the first value is four...'], ['I am not scientist, but the probability is...']))
        Traceback (the most recent call)
            ...
        NotRationalError

        >>> print(get_expected_value([QNumber('2'), QNumber('-3')], [QNumber('0.5')]))
        Traceback (the most recent call)
            ...
        VectorDimensionError

        >>> print(get_expected_value([QNumber('13'), QNumber('9')], [QNumber('-4'), QNumber('100')]))
        Traceback (the most recent call)
            ...
        ProbabilityError

        >>> print(get_expected_value([QNumber('-11'), QNumber('19')], [QNumber('0.2'), QNumber('0.3')]))
        Traceback (the most recent call)
            ...
        ProbabilityError
    """

    x_dimenstion: int = len(x)
    p_dimension: int = len(p)

    dimensions_are_mismatched: bool = x_dimenstion != p_dimension

    if dimensions_are_mismatched:
        raise VectorDimensionError

    probabilties_sum_is_not_one: bool = qsum(p) != QNumber("1")

    if probabilties_sum_is_not_one:
        raise ProbabilityError

    expected_value = QNumber("0")

    try:
        for value, probability in zip(x, p):
            probability_cant_exist: bool = not(QNumber("0") <= probability <= QNumber("1"))

            if probability_cant_exist:
                raise ProbabilityError

            value_probability_product: QNumber = value ** power * probability
            expected_value += value_probability_product

        return expected_value
    except (TypeError, AttributeError):
        raise NotRationalError


def get_dispersion(x: list[QNumber], p: list[QNumber]) -> QNumber:
    """Returns the dispersion from the given x and p.

    Args:
        x: the list of given x which are QNumber()-s.
        p: the list of given probabilities which are QNumber()-s like previous argument but every single probability should be in range 0 <= p <= 1 and the sum of them should be exactly 1.

    Raises:
        NotRationalError: If the given lists are not list[QNumber] type.
        VectorDimensionError: If the lists have different lengths or some of them has zero elements.
        ProbabilityError: If the total sum of p is not exactly 1 or some probability is not in range 0 <= p <= 1.

    Example:
        >>> print(get_dispersion([QNumber("2"), QNumber("-8"), QNumber("14")], [QNumber("0.25"), QNumber("0.5"), QNumber("0.25")]))
        '82'

        >>> print(get_dispersion(['I have to calculate the expected value...'], ['IT IS SO HARD...']))
        Traceback (the most recent call)
            ...
        NotRationalError

        >>> print(get_dispersion([QNumber('-19'), QNumber('13')], [QNumber('0.3')]))
        Traceback (the most recent call)
            ...
        VectorDimensionError

        >>> print(get_dispersion([QNumber('8'), QNumber('5')], [QNumber('-10'), QNumber('2')]))
        Traceback (the most recent call)
            ...
        ProbabilityError

        >>> print(get_dispersion([QNumber('-15'), QNumber('12')], [QNumber('0.45'), QNumber('0.15')]))
        Traceback (the most recent call)
            ...
        ProbabilityError
    """

    x_dimenstion: int = len(x)
    p_dimension: int = len(p)

    dimensions_are_mismatched: bool = x_dimenstion != p_dimension

    if dimensions_are_mismatched:
        raise VectorDimensionError

    probabilties_sum_is_not_one: bool = qsum(p) != QNumber("1")

    if probabilties_sum_is_not_one:
        raise ProbabilityError

    dispersion = get_expected_value(x, p, QNumber("2")) - (get_expected_value(x, p)) ** QNumber("2")
    return dispersion


def get_binomial_coefficient(n: QNumber, k: QNumber) -> QNumber:
    """Returns the binomial coefficient n choose k.
    
    Args:
        n: the total amount of given elements.
        k: the size of choosen group.

    Raises:
        NotRationalError: If the given numbers are not QNumber type.
        FactorialError: If the given numbers are not natural (or zero).

    Examples:
        >>> print(get_binomial_coefficient(QNumber("5"), QNumber("3")))
        '10'

        >>> print(get_binomial_coefficient(2.71, 3.14))
        Traceback (the most recent call)
            ...
        NotRationalError

        >>> print(get_binomial_coefficient(QNumber("2/3"), QNumber("9/7")))
        Traceback (the most recent call)
            ...
        NotNaturalError
    """

    try:
        binomial_coefficient: QNumber = n.factorial() / (k.factorial() * (n - k).factorial())
        return binomial_coefficient

    except (TypeError, AttributeError):
        raise NotRationalError


def get_bernoulli_probability(n: QNumber, k: QNumber, p: QNumber | None = None, q: QNumber | None = None) -> QNumber:
    """Returns the probability of the Bernoulli's trials.

    Args:
        n: the total amount of given elements.
        k: the size of choosen group.
        p: the probability of success.
        q: the probability of failure.

    Raises:
        NotRationalError: If the given numbers are not QNumber type or p and q are both unknown.
        FactorialError: If the given numbers are not natural (or zero).
        ZeroDivisionError: If powering zero to negative number occured.

    Examples:
        >>> print(get_bernoulli_probability(QNumber("5"), QNumber("3"), p=QNumber("1/6")))
        '125/3888'

        >>> print(get_bernoulli_probability(QNumber("5"), QNumber("3"), q=QNumber("5/6")))
        '125/3888'

        >>> print(get_bernoulli_probability(QNumber("5"), QNumber("3"), p=QNumber("1/6"), q=QNumber("5/6")))
        '125/3888'

        >>> print(get_bernoulli_probability("Three", "Four", p="Five"))
        Traceback (the most recent call)
            ...
        NotRationalError

        >>> print(get_bernoulli_probability(QNumber("10"), QNumber("6")))
        Traceback (the most recent call)
            ...
        NotRationalError

        >>> print(get_bernoulli_probability(QNumber("-1"), QNumber("-5"), p=QNumber("-9")))
        Traceback (the most recent call)
            ...
        FactorialError
    """

    p_and_q_are_unknown: bool = p is None and q is None
    only_p_is_known: bool = q is None
    only_q_is_known: bool = p is None

    try:
        if p_and_q_are_unknown:
            raise NotRationalError

        elif only_p_is_known:
            bernoulli_probability: QNumber = get_binomial_coefficient(n, k) * (p ** k) * ((QNumber("1") - p) ** (n - k)) #type: ignore
            return bernoulli_probability

        elif only_q_is_known:
            bernoulli_probability: QNumber = get_binomial_coefficient(n, k) * ((QNumber("1") - q) ** k) * (q ** (n - k)) #type: ignore
            return bernoulli_probability

        else:
            bernoulli_probability: QNumber = get_binomial_coefficient(n, k) * (p ** k) * (q ** (n - k)) #type: ignore
            return bernoulli_probability
    
    except (TypeError, AttributeError):
        raise NotRationalError

#endregion
