from __future__ import annotations


class NotRationalError(Exception):
    def __init__(self, message="Given number should be rational!"):
        self.message = message
        super().__init__(self.message)


class NotIntegerError(Exception):
    def __init__(self, message="Given number should be integer!"):
        self.message = message
        super().__init__(self.message)


class NotNaturalError(Exception):
    def __init__(self, message="Given number should be natural!"):
        self.message = message
        super().__init__(self.message)


class NegativeRootError(Exception):
    def __init__(self, message="Root can't exist if the degree is even and number is negative!"):
        self.message = message
        super().__init__(self.message)


class FactorialError(Exception):
    def __init__(self, message="Factorial exists only for natural numbers and zero!"):
        self.message = message
        super().__init__(self.message)


class InverseFactorialError(Exception):
    def __init__(self, message="Inverse factorial exists only if factorial of number is exactly equal to the given number and if number is natural or zero!"):
        self.message = message
        super().__init__(self.message)


class NotVectorError(Exception):
    def __init__(self, message="Given list is not QNumber vector!"):
        self.message = message
        super().__init__(self.message)


class VectorDimensionError(Exception):
    def __init__(self, message="Vectors should have the same dimension and vector shouldn't be a point with no coordinates!"):
        self.message = message
        super().__init__(self.message)


class ProbabilityError(Exception):
    def __init__(self, message="Probability should be in range 0 <= p <= 1 and the sum of probabilities should be exactly 1!"):
        self.message = message
        super().__init__(self.message)


class QNumber:
    """A rational number from the mathematical set ℚ.

    QNumber() is the datatype for storing mixed numbers with three integer parts: intpart, numerator and denominator.
    It guaranties absolute calculations presice, because integers don't have standard float type issues such as 0.1 + 0.2.
    QNumber() can be useful to avoid infinite periodic decimal numbers like 1/3 = 0.(3) and keep the values without errors.
    It parses integer numbers (set ℕ and ℤ), decimal and ratio fractions and standard form (set ℚ).
    Also QNumber() uses the Euclid algorhythm to reduce the fraction for storing the same value with less memory.

    Args:
        number: string that QNumber() parses to store mixed number. Default value is None.

    Raises:
        NotRationalError: If the QNumber() can't parse given string.
        ZeroDivisionError: If QNumber() tries to divide by zero.

    Example:
        >>> QNumber('1')
        '1'

        >>> Qnumber('1/3')
        '1/3'.

        >>> QNumber('3.14159265358979')
        '3.14159265358979'

        >>> QNumber('9*10^12')
        '900000000000'

        >>> QNumber('6/24')
        '1/4'

        >>> QNumber('-5/18')
        '-5/18'

        >>> QNumber('PI IS 3.14!!!')
        Traceback (the most recent call)
            ...
        NotRationalError

        >>> QNumber('1/0')
        Traceback (the most recent call)
            ...
        ZeroDivisionError
    """

    def __init__(self, number: str | None = None) -> None:
        self.number: str | None = number

        self.intpart: int = 0
        self.numerator: int = 0
        self.denominator: int = 1

        self.valid_tokens: str = "0123456789-/.*^"

        self._build()
        self._gcd()


    def _parse_integer(self) -> None:
        if self.number is None:
            return
        
        try:
            if self.number is None:
                raise NotRationalError

            self.intpart = int(self.number)
        except ValueError:
            raise NotRationalError


    def _parse_decimal_fraction(self) -> None:
        if self.number is None:
            return

        try:
            intpart, numerator = self.number.split(".")
            power = len(numerator)

            number_is_negative: bool = intpart[0] == "-"

            intpart = int(intpart)
            numerator = int(numerator)

            self.intpart = intpart
            self.numerator = -abs(numerator) if number_is_negative else numerator
            self.denominator = 10 ** power
        except (ValueError, IndexError):
            raise NotRationalError

                
    def _parse_ratio_fraction(self) -> None:
        if self.number is None:
            return

        try:
            numerator, denominator = self.number.split("/")

            numerator = int(numerator)
            denominator = int(denominator)

            denominator_is_zero: bool = denominator == 0

            if denominator_is_zero:
                raise ZeroDivisionError

            both_numbers_are_negative: bool = numerator < 0 and denominator < 0
            some_number_is_negative: bool = numerator < 0 or denominator < 0

            if both_numbers_are_negative:
                numerator *= -1
                denominator *= -1

                self.intpart = numerator // denominator
                self.numerator = numerator % denominator
                self.denominator = denominator

            elif some_number_is_negative:
                self.intpart = -(abs(numerator) // abs(denominator))
                self.numerator = -(abs(numerator) % abs(denominator))
                self.denominator = abs(denominator)

            else:
                self.intpart = numerator // denominator
                self.numerator = numerator % denominator
                self.denominator = denominator
        
        except ValueError:
            raise NotRationalError


    def _parse_standard_form(self) -> None:
        if self.number is None:
            return

        try:
            decimal_part, powered_ten = self.number.split("*")
            decimal_part_tokens: list[str] = decimal_part.split(".")
            ten, power = powered_ten.split("^")

            ten = int(ten)
            power = int(power)

            decimal_part_is_integer: bool = len(decimal_part_tokens) == 1
            decimal_part_is_fraction: bool = len(decimal_part_tokens) == 2

            power_is_positive: bool = power > 0
            power_is_zero: bool = power == 0
            power_is_negative: bool = power < 0

            if decimal_part_is_integer:

                if power_is_positive:
                    intpart = int(decimal_part)
                    self.intpart = intpart * ten ** power


                elif power_is_zero:
                    intpart = int(decimal_part)
                    self.intpart = intpart


                elif power_is_negative:
                    intpart = int(decimal_part)
                    denominator = ten ** -power

                    self.intpart = -(abs(intpart) // denominator) if intpart < 0 else intpart // denominator
                    self.numerator = -(abs(intpart) % denominator) if intpart < 0 else intpart % denominator
                    self.denominator = denominator

            elif decimal_part_is_fraction:

                if power_is_positive:
                    intpart = int("".join(decimal_part_tokens))
                    intpart_power: int = len(decimal_part_tokens[1])

                    numerator: int = intpart * ten ** power
                    denominator: int = ten ** intpart_power

                    self.intpart = -(abs(numerator) // denominator) if numerator < 0 else numerator // denominator
                    self.numerator = -(abs(numerator) % denominator) if numerator < 0 else numerator % denominator
                    self.denominator = denominator

                elif power_is_zero:
                    numerator = int("".join(decimal_part_tokens))
                    denominator: int = ten ** len(decimal_part_tokens[1])

                    self.intpart = -(abs(numerator) // denominator) if numerator < 0 else numerator // denominator
                    self.numerator = -(abs(numerator) % denominator) if numerator < 0 else numerator % denominator
                    self.denominator = denominator

                elif power_is_negative:
                    intpart = int("".join(decimal_part_tokens))
                    intpart_power: int = len(decimal_part_tokens[1])

                    numerator: int = intpart
                    denominator: int = ten ** (intpart_power - power)

                    self.intpart = -(abs(numerator) // denominator) if numerator < 0 else numerator // denominator
                    self.numerator = -(abs(numerator) % denominator) if numerator < 0 else numerator % denominator
                    self.denominator = denominator

        except ValueError:
            raise NotRationalError


    def _build(self) -> None:
        if self.number is None:
            return

        number_is_not_a_string: bool = not isinstance(self.number, str)

        if number_is_not_a_string:
            raise NotRationalError

        self.number = self.number.strip()

        for character in self.number:
            character_is_invalid: bool = character not in self.valid_tokens

            if character_is_invalid:
                raise NotRationalError

        valid_number_conditions: dict = {
            all([
                self.number.count("-") <= 1,
                self.number.count(".") == 0,
                self.number.count("/") == 0,
                self.number.count("*") == 0,
                self.number.count("^") == 0,
            ]): self._parse_integer,
            all([
                self.number.count("-") <= 2,
                self.number.count(".") == 1,
                self.number.count("/") == 0,
                self.number.count("*") == 0,
                self.number.count("^") == 0,
            ]): self._parse_decimal_fraction,
            all([
                self.number.count("-") <= 2,
                self.number.count(".") == 0,
                self.number.count("/") == 1,
                self.number.count("*") == 0,
                self.number.count("^") == 0,
            ]): self._parse_ratio_fraction,
            all([
                self.number.count("-") <= 2,
                self.number.count(".") <= 1,
                self.number.count("/") == 0,
                self.number.count("*") == 1,
                self.number.count("^") == 1,
            ]): self._parse_standard_form,
        }

        valid_number_conditions[True]()


    def _gcd(self) -> None:
        fraction_is_negative: bool = (self.numerator > 0 and self.denominator < 0) or (self.numerator < 0 and self.denominator > 0)

        self.numerator = abs(self.numerator)
        self.denominator = abs(self.denominator)

        temp_numerator: int = self.numerator
        temp_denominator: int = self.denominator

        temp_denominator_is_not_zero: bool = temp_denominator != 0

        while temp_denominator_is_not_zero:
            temp_numerator, temp_denominator = temp_denominator, temp_numerator % temp_denominator

            temp_denominator_is_not_zero: bool = temp_denominator != 0

        self.numerator //= temp_numerator
        self.denominator //= temp_numerator

        if fraction_is_negative:
            self.numerator *= -1


    def _integer_root(self, number: int, degree: int, precision: int = 2) -> QNumber:
        number_root_is_equal_to_the_number: bool = number in range(-1, 2)

        if number_root_is_equal_to_the_number:
            return QNumber(f"{number}")

        numerator: int = 0
        denominator: int = 1

        number_is_negative: bool = number < 0
        degree_is_odd: bool = degree % 2 != 0
        
        root_should_be_negative: bool = number_is_negative and degree_is_odd

        int_left = 0
        int_mid = 0
        int_right = abs(number)
        
        while True:
            int_mid = (int_left + int_right) // 2

            int_LHS: int = int_mid ** degree
            int_RHS: int = abs(number)

            matching_happened: bool = int_LHS == int_RHS
            overreaching_happened: bool = int_LHS > int_RHS
            notreaching_happened: bool = int_LHS < int_RHS

            if matching_happened:
                if root_should_be_negative:
                    numerator = -int_mid
                    break

                else:
                    numerator = int_mid
                    break
            
            elif overreaching_happened:
                int_right = int_mid
                
            elif notreaching_happened:
                current_digit_is_the_most_efficient: bool = (int_mid + 1) ** degree > int_RHS

                if current_digit_is_the_most_efficient:
                    if root_should_be_negative:
                        numerator = -int_mid
                        break
    
                    else:
                        numerator = int_mid
                        break
                else:
                    int_left = int_mid

        root_is_integer: bool = numerator ** degree == number

        if root_is_integer:
            return QNumber(f"{numerator}")

        for _ in range(precision):
            numerator *= 10
            denominator *= 10

            frac_left: int = 0
            frac_mid: int = 0
            frac_right: int = 10
            
            while True:
                frac_mid = (frac_left + frac_right) // 2

                frac_LHS: int = (numerator + frac_mid) ** degree
                frac_RHS: int = number * (denominator ** degree)

                matching_happened: bool = frac_LHS == frac_RHS
                overreaching_happened: bool = frac_LHS > frac_RHS
                notreaching_happened: bool = frac_LHS < frac_RHS
                
                if matching_happened:
                    numerator += frac_mid

                    if root_should_be_negative:    
                        return QNumber(f"{-abs(numerator)}/{denominator}")
                    
                    else:
                        return QNumber(f"{abs(numerator)}/{denominator}")
                
                elif overreaching_happened:
                    frac_right = frac_mid
                    
                elif notreaching_happened:
                    current_digit_is_the_most_efficient: bool = (numerator + frac_mid + 1) ** degree > frac_RHS

                    if current_digit_is_the_most_efficient:
                        numerator += frac_mid
                        break

                    else:
                        frac_left = frac_mid
        
        if root_should_be_negative:    
            return QNumber(f"{-abs(numerator)}/{denominator}")
        
        else:
            return QNumber(f"{abs(numerator)}/{denominator}")


    def _show(self) -> str:
        """Returns a string representation of the QNumber() value.
        
        Example:
            >>> print(QNumber("6/18")._show())
            '1/3'

            >>> print(QNumber("2.71")._show())
            '271/100'
        
        Returns:
            str: A string representation of the QNumber() value.
        """

        qnumber_is_integer: bool = self.is_Z()

        if qnumber_is_integer:
            qnumber: str = f"{self.intpart}"
            return qnumber

        else:
            qnumber: str = f"{self.get_numerator()}/{self.denominator}"
            return qnumber
        
            
    def is_N(self) -> bool:
        is_N: bool = self.intpart > 0 and self.numerator == 0
        return is_N


    def is_Z(self) -> bool:
        is_Z: bool = self.numerator == 0
        return is_Z


    def get_numerator(self) -> int:
        numerator: int = self.intpart * self.denominator + self.numerator
        return numerator


    def get_reciprocal(self) -> QNumber:
        reciprocal_qnumber = self ** QNumber("-1")
        return reciprocal_qnumber
        

    def factorial(self) -> QNumber:
        """Returns factorial of QNumber() value.

        Raises:
            FactorialError: If the QNumber() value is not natural number or zero.
        
        Example:
            >>> print(QNumber("5").factorial())
            '120'

            >>> print(QNumber("-3").factorial())
            Traceback (most recent call last)
                ...
            FactorialError
        """

        self_qnumber_is_zero_or_one: bool = self == QNumber("0") or self == QNumber("1")

        if self_qnumber_is_zero_or_one:
            return QNumber("1")

        self_qnumber_is_not_natural: bool = not self.is_N()

        if self_qnumber_is_not_natural:
            raise FactorialError

        factorial: int = 1

        for multiplier in range(2, self.intpart + 1):
            factorial *= multiplier

        return QNumber(f"{factorial}")


    def inverse_factorial(self) -> QNumber:
        """Returns inverse factorial of QNumber() value.

        Raises:
            InverseFactorialError: If the QNumber() value is not natural number or zero.
        
        Example:
            >>> print(QNumber("120").inverse_factorial())
            '5'

            >>> print(QNumber("-3").inverse_factorial())
            Traceback (most recent call last)
                ...
            InverseFactorialError
        """

        self_qnumber_is_zero_or_one: bool = self == QNumber("0") or self == QNumber("1")
        
        if self_qnumber_is_zero_or_one:
            return QNumber("1")

        self_qnumber_is_not_natural: bool = not self.is_N()

        if self_qnumber_is_not_natural:
            raise InverseFactorialError

        factorial: int = 2
        multiplier: int = 2

        while True:
            factorial = factorial * (multiplier + 1)
            multiplier += 1

            matching_happened: bool = factorial == self.intpart
            overreaching_happened: bool = factorial > self.intpart

            if matching_happened:
                return QNumber(f"{multiplier}")

            elif overreaching_happened:
                raise InverseFactorialError


    def fibonacci(self) -> QNumber:
        """Returns fibonacci number that stays in place that is QNumber() value.

        Raises:
            NotNaturalError: If the QNumber() value is not natural number.
        
        Example:
            >>> print(QNumber("5").fibonacci())
            '8'

            >>> print(QNumber("-10").fibonacci())
            Traceback (most recent call last)
                ...
            NotNaturalError
        """

        index_is_not_natural: bool = not self.is_N()

        if index_is_not_natural:
            raise NotNaturalError

        first_number: int = 0
        second_number: int = 1
        fibonacci_sum: int = 0

        for _ in range(self.intpart):
            fibonacci_sum = first_number + second_number
            first_number = second_number
            second_number = fibonacci_sum

        return QNumber(f"{fibonacci_sum}")
                

    def root(self, degree: int, precision: int = 2) -> QNumber:
        """Returns the root of integer degree by using binary search for guessing digits.

        Args:
            degree: the integer number that represents **the root degree**. It can be positive and negative, **but never zero**!
            precision: the integer number that represents **the root presicion**: digits amount after the comma. Default value is **2**.

        Returns:
            QNumber() object that keeps the root value.

        Raises:
            NotIntegerError: If the degree is not integer. It's made to separate power and root as opposite operations.
            ZeroDivisionError: If the degree is zero (because the exponent becomes x/0, causing the division by zero).
            NegativeRootError: If the number is negative and root degree is even, becase even degree always returns >= 0.
            NotNaturalError: If the precision is not natural integer number.

        Example:
            >>> print(QNumber("16").root(2))
            '4'

            >>> print(QNumber("-27").root(3))
            '-3'

            >>> print(QNumber("243").root(2.5, "calc this thing please"))
            Traceback (most recent call last):
                ...
            NotIntegerError

            >>> print(QNumber("1").root(0))
            Traceback (most recent call last):
                ...
            ZeroDivisionError

            >>> print(QNumber("-81").root(4))
            Traceback (most recent call last):
                ...
            NegativeRootError

            >>> print(QNumber("216").root(3, -3))
            Traceback (most recent call last):
                ...
            NotNaturalError
        """

        degree_is_not_integer: bool = not isinstance(degree, int)
        precision_is_not_integer: bool = not isinstance(precision, int)

        if degree_is_not_integer or precision_is_not_integer:
            raise NotIntegerError

        precision_is_not_natural: bool = precision <= 0

        if precision_is_not_natural:
            raise NotNaturalError

        degree_is_positive: bool = degree > 0
        degree_is_zero: bool = degree == 0
        degree_is_negative: bool = degree < 0
        degree_is_one: bool = degree == 1

        numerator: int = self.get_numerator()
        denominator: int = self.denominator

        if degree_is_zero:
            raise ZeroDivisionError
        
        elif degree_is_one:
            root = QNumber(f"{numerator}") / QNumber(f"{denominator}")
            return root

        even_root_is_invalid: bool = (numerator < 0 and degree % 2 == 0) or (denominator < 0 and degree % 2 == 0)

        if even_root_is_invalid:
            raise NegativeRootError

        numerator_root: QNumber = self._integer_root(numerator, degree=abs(degree), precision=precision)
        denominator_root: QNumber = self._integer_root(denominator, degree=abs(degree), precision=precision)

        if degree_is_positive:
            root: QNumber = numerator_root / denominator_root
            return root

        elif degree_is_negative:
            root: QNumber = denominator_root / numerator_root
            return root

        return QNumber()
        

    def sqrt(self, precision: int = 2) -> QNumber:
        """Returns the square root of integer degree by using root() method.
        
        Args:
            precision: the integer number that represents **the root presicion**: digits amount after the comma. Default value is **2**.

        Returns:
            QNumber() object that keeps the root value.

        Raises:
            NegativeRootError: If the number is negative and root degree is even, becase even degree always returns >= 0.
            NotIntegerError: if given precision is not integer number (type int).

        Example:
            >>> print(QNumber("16").sqrt())
            '4'

            >>> print(QNumber("-36").sqrt())
            Traceback (most recent call last):
                ...
            NegativeRootError
                
            >>> print(QNumber("144").sqrt("CALCULATE THE SQRT FOR MEEEE!!!!"))
            Traceback (most recent call last):
                ...
            NotIntegerError
        """

        square_root: QNumber = self.root(degree=2, precision=precision)
        return square_root


    def cbrt(self, precision: int = 2) -> QNumber:
        """Returns the cube root of integer degree by using root() method.
                
        Args:
            precision: the integer number that represents **the root presicion**: digits amount after the comma. Default value is **2**.

        Returns:
            QNumber() object that keeps the root value.

        Raises:
            NotIntegerError: if given precision is not integer number (type int).

        Example:
            >>> print(QNumber("343").cbrt())
            '7'

            >>> print(QNumber("-27").cbrt())
            '-3'

            >>> print(QNumber("64").cbrt("THREE DIGITS AFTER THE COMMA!"))
            Traceback (most recent call last):
                ...
            NotIntegerError
        """

        cube_root: QNumber = self.root(degree=3, precision=precision)
        return cube_root


    def __add__(self, other: QNumber) -> QNumber:
        qnumber = QNumber()

        numerator: int = other.denominator * (self.get_numerator()) + self.denominator * (other.intpart * other.denominator + other.numerator)
        denominator: int = self.denominator * other.denominator

        both_numbers_are_negative: bool = numerator < 0 and denominator < 0
        some_number_is_negative: bool = numerator < 0 or denominator < 0

        if both_numbers_are_negative:
            numerator *= -1
            denominator *= -1

            qnumber.intpart = numerator // denominator
            qnumber.numerator = numerator % denominator
            qnumber.denominator = denominator

        elif some_number_is_negative:
            qnumber.intpart = -(abs(numerator) // abs(denominator))
            qnumber.numerator = -(abs(numerator) % abs(denominator))
            qnumber.denominator = abs(denominator)

        else:
            qnumber.intpart = numerator // denominator
            qnumber.numerator = numerator % denominator
            qnumber.denominator = denominator

        qnumber._gcd()
        return qnumber


    def __sub__(self, other: QNumber) -> QNumber:
        qnumber = QNumber()

        numerator: int = other.denominator * (self.get_numerator()) - self.denominator * (other.intpart * other.denominator + other.numerator)
        denominator: int = self.denominator * other.denominator

        both_numbers_are_negative: bool = numerator < 0 and denominator < 0
        some_number_is_negative: bool = numerator < 0 or denominator < 0

        if both_numbers_are_negative:
            numerator *= -1
            denominator *= -1

            qnumber.intpart = numerator // denominator
            qnumber.numerator = numerator % denominator
            qnumber.denominator = denominator

        elif some_number_is_negative:
            qnumber.intpart = -(abs(numerator) // abs(denominator))
            qnumber.numerator = -(abs(numerator) % abs(denominator))
            qnumber.denominator = abs(denominator)

        else:
            qnumber.intpart = numerator // denominator
            qnumber.numerator = numerator % denominator
            qnumber.denominator = denominator

        qnumber._gcd()
        return qnumber


    def __mul__(self, other: QNumber) -> QNumber:
        qnumber = QNumber()

        numerator: int = self.get_numerator() * (other.intpart * other.denominator + other.numerator)
        denominator: int = self.denominator * other.denominator

        both_numbers_are_negative: bool = numerator < 0 and denominator < 0
        some_number_is_negative: bool = numerator < 0 or denominator < 0

        if both_numbers_are_negative:
            numerator *= -1
            denominator *= -1

            qnumber.intpart = numerator // denominator
            qnumber.numerator = numerator % denominator
            qnumber.denominator = denominator

        elif some_number_is_negative:
            qnumber.intpart = -(abs(numerator) // abs(denominator))
            qnumber.numerator = -(abs(numerator) % abs(denominator))
            qnumber.denominator = abs(denominator)

        else:
            qnumber.intpart = numerator // denominator
            qnumber.numerator = numerator % denominator
            qnumber.denominator = denominator

        qnumber._gcd()
        return qnumber


    def __truediv__(self, other: QNumber) -> QNumber:
        qnumber = QNumber()

        divisor_is_zero: bool = other == QNumber("0")

        if divisor_is_zero:
            raise ZeroDivisionError
        
        numerator: int = self.get_numerator() * other.denominator
        denominator: int = other.get_numerator() * self.denominator

        both_numbers_are_negative: bool = numerator < 0 and denominator < 0
        some_number_is_negative: bool = numerator < 0 or denominator < 0

        if both_numbers_are_negative:
            numerator *= -1
            denominator *= -1

            qnumber.intpart = numerator // denominator
            qnumber.numerator = numerator % denominator
            qnumber.denominator = denominator

        elif some_number_is_negative:
            qnumber.intpart = -(abs(numerator) // abs(denominator))
            qnumber.numerator = -(abs(numerator) % abs(denominator))
            qnumber.denominator = abs(denominator)

        else:
            qnumber.intpart = numerator // denominator
            qnumber.numerator = numerator % denominator
            qnumber.denominator = denominator

        qnumber._gcd()
        return qnumber


    def __pow__(self, other: QNumber) -> QNumber:
        qnumber = QNumber()

        power_is_not_integer: bool = not other.is_Z()

        if power_is_not_integer:
            raise NotIntegerError

        base_is_zero_and_power_is_not_positive: bool = self == QNumber("0") and other < QNumber("0")

        if base_is_zero_and_power_is_not_positive:
            raise ZeroDivisionError

        numerator: int = self.get_numerator()
        denominator: int = self.denominator

        power_is_positive: bool = other.intpart > 0
        power_is_zero: bool = other.intpart == 0
        power_is_negative: bool = other.intpart < 0

        if power_is_positive:
            numerator **= other.intpart
            denominator **= other.intpart

            qnumber.intpart = -(abs(numerator) // denominator) if numerator < 0 else numerator // denominator
            qnumber.numerator = -(abs(numerator) % denominator) if numerator < 0 else numerator % denominator
            qnumber.denominator = denominator

        elif power_is_zero:
            return QNumber("1")

        elif power_is_negative:
            numerator **= -other.intpart
            denominator **= -other.intpart

            qnumber.intpart = -(abs(denominator) // numerator) if denominator < 0 else denominator // numerator
            qnumber.numerator = -(abs(denominator) % numerator) if denominator < 0 else denominator % numerator
            qnumber.denominator = numerator

        qnumber._gcd()
        return qnumber
    

    def __hash__(self) -> int:
        numerator: int = self.get_numerator()
        denominator: int = self.denominator

        fraction: tuple = (numerator, denominator)
        fraction_hash: int = hash(fraction)
        return fraction_hash


    def __str__(self) -> str:
        qnumber: str = self._show()
        return qnumber


    def __repr__(self) -> str:
        qnumber: str = f"QNumber('{self}')"
        return qnumber


    def __eq__(self, other: QNumber) -> bool:
        comparing_result: bool = other.denominator * self.get_numerator() == self.denominator * other.get_numerator()
        return comparing_result


    def __ne__(self, other: QNumber) -> bool:
        comparing_result: bool = other.denominator * self.get_numerator() != self.denominator * other.get_numerator()
        return comparing_result


    def __lt__(self, other: QNumber) -> bool:
        comparing_result: bool = other.denominator * self.get_numerator() < self.denominator * other.get_numerator()
        return comparing_result
    
    
    def __le__(self, other: QNumber) -> bool:
        comparing_result: bool = other.denominator * self.get_numerator() <= self.denominator * other.get_numerator()
        return comparing_result
    

    def __gt__(self, other: QNumber) -> bool:
        comparing_result: bool = other.denominator * self.get_numerator() > self.denominator * other.get_numerator()
        return comparing_result
        
        
    def __ge__(self, other: QNumber) -> bool:
        comparing_result: bool = other.denominator * self.get_numerator() >= self.denominator * other.get_numerator()
        return comparing_result


    def __neg__(self) -> QNumber:
        negative_qnumber = self * QNumber("-1")
        return negative_qnumber


class Vector:
    """A list with QNumber()-s inside which represents vector.

    Args:
        vector: A QNumber()-s list that is used to store a vector coordinates. It always should be a list. Can be empty.

    Raises:
        NotVectorError: If the given vector list is not actually a list.
        VectorDimensionError: If the vectors don't have the exact same length.

    Examples:
        >>> Vector([QNumber('3'), QNumber('0.1'), QNumber('0.04')])

        >>> Vector([QNumber('1/2'), QNumber('2.71')]) + Vector([QNumber('1.5'), QNumber('-71/100')])
        Vector([QNumber('2'), QNumber('2')])

        >>> Vector([QNumber('5/7'), QNumber('-4/9')]) * QNumber('63')
        Vector([QNumber('45'), QNumber('-28')])

        >>> Vector([QNumber('-2/3'), QNumber('5/6')]) @ Vector([QNumber('3'), QNumber('6')])
        QNumber('3')

        >>> Vector([QNumber('3'), QNumber('4'), QNumber('12')]).magnitude()
        QNumber('13')

        >>> Vector([QNumber('5/7'), QNumber('4/9')]) - Vector({'Calculate this': QNumber('2/7')})
        Traceback (the most recent call)
            ...
        NotVectorError

        >>> Vector([QNumber('1/4'), QNumber('0')]) + Vector([QNumber('1*10^2')])
        Traceback (the most recent call)
            ...
        VectorDimensionError
    """

    def __init__(self, vector: list[QNumber] = []) -> None:
        self.vector: list[QNumber] = vector

        self.dimension: int = 0
        self.is_point: bool = True

        self._build()


    def _build(self) -> None:
        vector_is_not_list: bool = not isinstance(self.vector, list)

        if vector_is_not_list:
            raise NotVectorError

        else:
            vector_dimension: int = len(self.vector)

            self.dimension = vector_dimension
            self.is_point = vector_dimension == 0


    def __add__(self, other: Vector) -> Vector:
        coordinates: list[QNumber] = []

        both_vectors_are_points: bool = self.is_point and other.is_point
        dimensions_are_not_matching: bool = self.dimension != other.dimension

        if both_vectors_are_points:
            return Vector()

        elif dimensions_are_not_matching:
            raise VectorDimensionError

        for first_vector_coordinate, second_vector_coordinate in zip(self.vector, other.vector):
            coordinates_sum: QNumber = first_vector_coordinate + second_vector_coordinate
            coordinates.append(coordinates_sum)

        return Vector(coordinates)

        
    def __sub__(self, other: Vector) -> Vector:
        coordinates: list[QNumber] = []

        both_vectors_are_points: bool = self.is_point and other.is_point
        dimensions_are_not_matching: bool = self.dimension != other.dimension

        if both_vectors_are_points:
            return Vector()

        elif dimensions_are_not_matching:
            raise VectorDimensionError

        for first_vector_coordinate, second_vector_coordinate in zip(self.vector, other.vector):
            coordinates_difference: QNumber = first_vector_coordinate - second_vector_coordinate
            coordinates.append(coordinates_difference)

        return Vector(coordinates)


    def __matmul__(self, other: Vector) -> QNumber:
        dot_product = QNumber("0")

        both_vectors_are_points: bool = self.is_point and other.is_point
        dimensions_are_not_matching: bool = self.dimension != other.dimension

        if both_vectors_are_points:
            return dot_product

        elif dimensions_are_not_matching:
            raise VectorDimensionError

        for first_vector_coordinate, second_vector_coordinate in zip(self.vector, other.vector):
            coordinates_product: QNumber = first_vector_coordinate * second_vector_coordinate
            dot_product += coordinates_product

        return dot_product


    def __mul__(self, scalar: QNumber) -> Vector:
        coordinates: list[QNumber] = []

        if self.is_point:
            return Vector()

        for vector_coordinate in self.vector:
            scaled_coordinate: QNumber = vector_coordinate * scalar
            coordinates.append(scaled_coordinate)

        return Vector(coordinates)


    def magnitude(self) -> QNumber:
        magnitude = QNumber("0")

        if self.is_point:
            return magnitude

        for vector_coordinate in self.vector:
            squared_coordinate: QNumber = vector_coordinate ** QNumber("2")
            magnitude += squared_coordinate

        magnitude = magnitude.sqrt()
        return magnitude


    def __eq__(self, other: Vector) -> bool:
        both_vectors_are_points: bool = self.is_point and other.is_point
        dimensions_are_not_matching: bool = self.dimension != other.dimension

        if both_vectors_are_points:
            return True

        elif dimensions_are_not_matching:
            return False

        vectors_are_equal: bool = self.vector == other.vector
        return vectors_are_equal


    def __repr__(self) -> str:
        vector_coordinates: list = [coordinate.__repr__() for coordinate in self.vector]
        vector: str = f"Vector({', '.join(vector_coordinates)})"
        return vector
