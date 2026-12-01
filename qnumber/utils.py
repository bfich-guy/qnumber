from qnumber.core import QNumber, ProbabilityError, NotRationalError, VectorDimensionError, VectorMagnitudeError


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
            qprod *= qnumber

        return qprod
    except (TypeError, AttributeError):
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
        return roots
    except ((TypeError, AttributeError)):
        raise NotRationalError


def get_vector_coordinates(start: list[QNumber], end: list[QNumber]) -> list[QNumber]:
    """Returns the vector coordinates from given 2 points.

    Raises:
        NotRationalError: If the given lists are not list[QNumber] type.
        VectorDimensionError: If the lists have different lengths or some of them has zero elements.

    Example:
        >>> print(get_vector_coordinates([QNumber('0'), QNumber('0')], [QNumber('3'), QNumber('4')]))
        [QNumber('3'), QNumber('4')]

        >>> print(get_vector_coordinates(['CALCULATE THIS VECTOR FOR ME!'], ['So the first point A is...']))
        Traceback (the most recent call)
            ...
        NotRationalError

        >>> print(get_vector_coordinates([QNumber('0')], [QNumber('3'), QNumber('4'), QNumber('5')]))
        Traceback (the most recent call)
            ...
        VectorDimensionError
    """

    start_dimenstion: int = len(start)
    end_dimension: int = len(end)

    dimensions_are_mismatched: bool = start_dimenstion != end_dimension

    if dimensions_are_mismatched:
        raise VectorDimensionError

    vector_coordinates: list[QNumber] = []

    try:
        for end_coordinate, start_coordinate in zip(end, start):
            delta_coordinate: QNumber = end_coordinate - start_coordinate
            vector_coordinates.append(delta_coordinate)

        return vector_coordinates
    except (TypeError, AttributeError):
        raise NotRationalError


def get_vector_magnitude(vector_coordinates: list[QNumber]) -> QNumber:
    """Returns the vector magnitude from it's given coordinates.

    Raises:
        NotRationalError: If the given list are not list[QNumber] type.

    Example:
        >>> print(get_vector_magnitude([QNumber('3'), QNumber('4'), QNumber('12')]))
        '13'

        >>> print(get_vector_magnitude(['The egyptian triangle which is 3, and 4, and...']))
        Traceback (the most recent call)
            ...
        NotRationalError
    """
    
    vector_magnitude = QNumber("0")

    try:
        for delta_coordinate in vector_coordinates:
            vector_magnitude += delta_coordinate ** QNumber("2")

        vector_magnitude = vector_magnitude.sqrt()
        return vector_magnitude
    except (TypeError, AttributeError):
        raise NotRationalError


def get_vector_dot_product(vector_1: list[QNumber], vector_2: list[QNumber]) -> QNumber:
    """Returns the vectors dot product from the given vectors coordinates.

    Raises:
        NotRationalError: If the given lists are not list[QNumber] type.
        VectorDimensionError: If the lists have different lengths or some of them has zero elements.

    Example:
        >>> print(get_vector_dot_product([QNumber('8'), QNumber('10')], [QNumber('-5'), QNumber('-6')]))
        '-100'

        >>> print(get_vector_dot_product(['So the first vector is eight and ten!'], ['And the second one is...']))
        Traceback (the most recent call)
            ...
        NotRationalError

        >>> print(get_vector_dot_product([QNumber('13'), QNumber('9')], [QNumber('-4')]))
        Traceback (the most recent call)
            ...
        VectorDimensionError
    """

    vector_1_dimenstion: int = len(vector_1)
    vector_2_dimension: int = len(vector_2)

    dimensions_are_mismatched: bool = vector_1_dimenstion != vector_2_dimension
    some_vector_is_point: bool = not vector_1_dimenstion or not vector_2_dimension

    if dimensions_are_mismatched or some_vector_is_point:
        raise VectorDimensionError

    vector_dot_product = QNumber("0")

    try:
        for vector_1_coordinate, vector_2_coordinate in zip(vector_1, vector_2):
            coordinates_product: QNumber = vector_1_coordinate * vector_2_coordinate
            vector_dot_product += coordinates_product

        return vector_dot_product
    except (TypeError, AttributeError):
        raise NotRationalError


def get_vector_angle_cosinus(vector_1_magnitude: QNumber, vector_2_magnitude: QNumber, vector_dot_product: QNumber) -> QNumber:
    """Returns the cosinus of the angle between two given vectors.

    Raises:
        NotRationalError: If the given arguments are not list[QNumber] type.
        VectorMagnitudeError: If the magnitude of some vector is negative.
        ZeroDivisionError: If some of the magnitude is zero.

    Example:
        >>> print(get_vector_angle_cosinus(QNumber('9'), QNumber('18'), QNumber('0')))
        '1'

        >>> print(get_vector_angle_cosinus('I think the first value is four...', 'I am not scientist, but the probability is...', QNumber('0.5')))
        Traceback (the most recent call)
            ...
        NotRationalError

        >>> print(get_vector_angle_cosinus(QNumber('-5'), QNumber('-10'), QNumber('0.707')))
        Traceback (the most recent call)
            ...
        VectorMagnitudeError

        >>> print(get_vector_angle_cosinus(QNumber('5'), QNumber('0'), QNumber('0.65')))
        Traceback (the most recent call)
            ...
        ZeroDivisionError
    """

    try:
        some_magnitude_is_negative: bool = vector_1_magnitude < QNumber("0") or vector_2_magnitude < QNumber("0")

        if some_magnitude_is_negative:
            raise VectorMagnitudeError

        vector_angle_cosinus: QNumber = vector_dot_product / (vector_1_magnitude * vector_2_magnitude)
        return vector_angle_cosinus
    except (TypeError, AttributeError):
        raise NotRationalError


def get_expected_value(x: list[QNumber], p: list[QNumber], power: QNumber = QNumber("1")) -> QNumber:
    """Returns the expected value from given values and probabilities.

    Raises:
        NotRationalError: If the given lists are not list[QNumber] type.
        VectorDimensionError: If the lists have different lengths or some of them has zero elements.
        ProbabilityError: If the total sum of probabilities is not exactly 1 or some probability is not in range 0 <= p <= 1.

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
    """Returns the dispersion from the given values and probabilities.

    Raises:
        NotRationalError: If the given lists are not list[QNumber] type.
        VectorDimensionError: If the lists have different lengths or some of them has zero elements.
        ProbabilityError: If the total sum of probabilities is not exactly 1 or some probability is not in range 0 <= p <= 1.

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
