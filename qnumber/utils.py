from qnumber.core import NotRationalError, NegativeRootError, QNumber


def qsum(qnumbers: list[QNumber]) -> QNumber:
    """Returns sum of the QNumber()-s in the given list.
        
    Args:
        qnumbers: the list of QNumber()-s.

    Raises:
        NotRationalError: If the arguments are not QNumber()-s.

    Examples:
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
    except TypeError:
        raise NotRationalError


def qprod(qnumbers: list[QNumber]) -> QNumber:
    """Returns product of the QNumber()-s in the given list.
            
    Args:
        qnumbers: the list of QNumber()-s.

    Raises:
        NotRationalError: If the arguments are not QNumber()-s.

    Examples:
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
            qprod *= qnumber

        return qprod
    except TypeError:
        raise NotRationalError


def solve_quadratic_equation(a: QNumber, b: QNumber = QNumber("0"), c: QNumber = QNumber("0"), root_presicion: int = 2) -> list[QNumber]:
    """Returns quadratic equation roots by using discriminant (D).
    
    Args:
        a: quadratic coefficient.
        b: linear coefficient. Default value is 0.
        c: constant term. Default value is 0.
        root_precision: the precision of the square root (digits after comma) if √D is irrational.

    Raises:
        NotRationalError: If the arguments are not QNumber()-s.
        ZeroDivisionError: If the quadratic coefficient is zero (since the equation becomes linear).

    Examples:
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
    """

    try:
        D: QNumber = (b ** QNumber("2")) - QNumber("4") * a * c
        D = D.sqrt(root_presicion)

        x1: QNumber = (-b - D) / (QNumber("2") * a)
        x2: QNumber = (-b + D) / (QNumber("2") * a)

        roots: list[QNumber] = [x1, x2]
        return roots
    except (TypeError):
        raise NotRationalError
