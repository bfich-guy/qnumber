from __future__ import annotations


#region Errors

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


class CalculatorError(Exception):
    def __init__(self, message="Given to calculator objects and operations signs should be valid QNumber()-s and strings!"):
        self.message = message
        super().__init__(self.message)

#endregion


#region Core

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

        >>> QNumber('9e12')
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

        self.valid_tokens: str = "0123456789-/.e"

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

            intpart_does_not_exist: bool = not intpart

            if intpart_does_not_exist:
                raise NotRationalError

            number_is_negative: bool = intpart[0] == "-"

            intpart = int(intpart)
            numerator = int(numerator)

            self.intpart = intpart
            self.numerator = -abs(numerator) if number_is_negative else numerator
            self.denominator = 10 ** power
        except ValueError:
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
            qnumber, ten_power = self.number.split("e")

            qnumber = QNumber(f"{qnumber}")
            ten_power = QNumber(f"{ten_power}")

            ten_power_is_zero: bool = ten_power == QNumber("0")

            if ten_power_is_zero:
                self.intpart = 1

            else:
                self.__dict__ = (qnumber * QNumber("10") ** ten_power).__dict__
            
        except ValueError:
            raise NotRationalError


    def _build(self) -> None:
        if self.number is None:
            return

        number_is_not_a_string: bool = not isinstance(self.number, str)

        if number_is_not_a_string:
            raise NotRationalError

        self.number = self.number.strip()
        characters_map: dict[str, int] = {}

        for character in self.number:
            character_is_invalid: bool = character not in self.valid_tokens

            if character_is_invalid:
                raise NotRationalError

            else:
                character_is_not_seen: bool = character not in characters_map

                if character_is_not_seen:
                    characters_map[character] = 1

                else:
                    characters_map[character] += 1

        for character in self.valid_tokens:
            if character not in characters_map:
                characters_map[character] = 0


        qnumber_is_integer: bool = all([
            characters_map["-"] <= 1,
            characters_map["."] == 0,
            characters_map["/"] == 0,
            characters_map["e"] == 0,
        ])

        qnumber_is_decimal_fraction: bool = all([
            characters_map["-"] <= 1,
            characters_map["."] == 1,
            characters_map["/"] == 0,
            characters_map["e"] == 0,
        ])

        qnumber_is_ratio_fraction: bool = all([
            characters_map["-"] <= 2,
            characters_map["."] == 0,
            characters_map["/"] == 1,
            characters_map["e"] == 0,
        ])

        qnumber_is_standard_form: bool = all([
            characters_map["-"] <= 2,
            characters_map["."] <= 1,
            characters_map["/"] <= 1,
            characters_map["e"] == 1,
        ])

        if qnumber_is_integer:
            self._parse_integer()

        elif qnumber_is_decimal_fraction:
            self._parse_decimal_fraction()
        
        elif qnumber_is_ratio_fraction:
            self._parse_ratio_fraction()

        elif qnumber_is_standard_form:
            self._parse_standard_form()

        else:
            raise NotRationalError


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

#endregion


#region Utils

def qsum(qnumbers: list[QNumber]) -> QNumber:
    """Returns sum of the QNumber()-s in the given list.

    If the list is empty, it returns QNumber("0").
        
    Args:
        qnumbers: the list of QNumber()-s.

    Raises:
        NotRationalError: If the arguments are not QNumber()-s.

    Example:
        >>> print(qsum([QNumber("-10.5"), QNumber("3/2"), QNumber("5e2")]))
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

    If the list is empty, it returns QNumber("1").
            
    Args:
        qnumbers: the list of QNumber()-s.

    Raises:
        NotRationalError: If the arguments are not QNumber()-s.

    Example:
        >>> print(qprod([QNumber("2"), QNumber("0.5"), QNumber("50e-1")]))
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


#region Objects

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

        >>> Vector([QNumber('1/4'), QNumber('0')]) + Vector([QNumber('1e2')])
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


class TwoOperandCalculator:
    """A stateless calculator for two QNumber()-s and given operation sign.

    To input QNumber()-s into calculator, use method .add().
    Default values are QNumber("0") and default value of sign is empty string.
    
    Supported operations signs are strings that has following values:
        +, plus
        -, minus
        *, multiply
        /, divide
        **, power
        2√ - square root
        3√ - cubic root
        ! - factorial
        ? - inverse factorial
        F - Fibonacci number

    """

    def __init__(self) -> None:
        self.first_number: QNumber = QNumber("0")
        self.second_number: QNumber = QNumber("0")
        self.operation_sign: str = ""

        self.valid_signs = set((
            "+", "-", "*", "/", "**", "2√", "3√", "!", "?", "F",
        ))


    def add(self, x: QNumber, y: QNumber, sign: str) -> None:
        """A method for input QNumber()-s and operation sign into calculator.

        Args:
            x: First QNumber()
            y: Second QNumber()
            sign: A string that represents the operation. Valid values are: +, -, *, /, **, 2√, 3√, !, ?, F.

        Raises:
            CalculatorError: If given arguments are not QNumber()-s and string or string itself is not valid operation sign.

        Examples:
            >>> TwoOperandCalculator().add(QNumber("1/3"), QNumber("2/3"), "+")
            None

            >>> TwoOperandCalculator().add(1, 1, "PLUS")
            Traceback (the most recent call)
                ...
            CalculatorError
        """

        types_are_not_valid: bool = not any([
            isinstance(x, QNumber),
            isinstance(y, QNumber),
            isinstance(sign, str),
        ])

        if types_are_not_valid:
            raise CalculatorError

        operation_sign_is_not_valid: bool = sign not in self.valid_signs

        if operation_sign_is_not_valid:
            raise CalculatorError

        self.first_number = x
        self.second_number = y
        self.operation_sign = sign


    def clean(self) -> None:
        """A method for cleaning calculator memory by setting the Qnumber()-s into zero and making the operation sign empty string."""

        self.first_number = QNumber("0")
        self.second_number = QNumber("0")
        self.operation_sign = ""


    def calculate(self) -> QNumber:
        """A method for calculating QNumber()-s by two given and operation sign.

        If no .add() method has been called, it returns QNumber("0").
        After calculation it cleans the memory of calculator by .clean() method.

        Raises:
            ZeroDivisionError: If division by zero occured.
            NegativeRootError: Read sqrt() method documentation of QNumber().
            FactorialError: Read factorial() method documentation of QNumber().
            InverseFactorialError: Read inverse_factorial() method documentation of QNumber().
            NotNaturalError: Read fibonacci() method documentation of QNumber().

        Examples:
            >>> print(TwoOperandCalculator().calculate())
            '0'

            >>> x = TwoOperandCalculator().add(QNumber("1/3"), QNumber("2/3"), "+")
            >>> print(x.calculate())
            '1'
        """

        calculations_map: dict = {
            "+": lambda: self.first_number + self.second_number,
            "-": lambda: self.first_number - self.second_number,
            "*": lambda: self.first_number * self.second_number,
            "/": lambda: self.first_number / self.second_number,
            "**": lambda: self.first_number ** self.second_number,
            "2√": lambda: self.first_number.sqrt(),
            "3√": lambda: self.first_number.cbrt(),
            "!": lambda: self.first_number.factorial(),
            "?": lambda: self.first_number.inverse_factorial(),
            "F": lambda: self.first_number.fibonacci(),
            "": lambda: QNumber("0"),
        }

        function = calculations_map[self.operation_sign]
        result: QNumber = function()

        self.clean()

        return result


class FractionCalculator:
    """A stateless calculator for fraction with QNumber()-s.

    To input QNumber()-s into calculator, use method .add().
    """

    def __init__(self) -> None:
        self.numerator: list[QNumber] = []
        self.denominator: list[QNumber] = []


    def add(self, x: list[QNumber], y: list[QNumber]) -> None:
        """A method for input QNumber()-s into fraction.

        Args:
            x: Fraction numerator
            y: Fraction denominator

        Raises:
            CalculatorError: If given arguments are not list of QNumber()-s.

        Examples:
            >>> FractionCalculator().add([QNumber("1/3"), QNumber("3/4")], [QNumber("4/7"), QNumber("7/12")])
            None

            >>> FractionCalculator().add((True, None), (1, "string"))
            Traceback (the most recent call)
                ...
            CalculatorError
        """

        types_are_not_valid: bool = not any([
            isinstance(x, list),
            isinstance(y, list),
        ])

        if types_are_not_valid:
            raise CalculatorError

        self.numerator = x
        self.denominator = y


    def clean(self) -> None:
        """A method for cleaning calculator memory by setting the numerator and denominator into empty lists."""

        self.numerator = []
        self.denominator = []


    def calculate(self) -> QNumber:
        """A method for calculating QNumber()-s by two given and operation sign.

        If no .add() method has been called or both lists are empty, it returns QNumber("1").
        After calculation it cleans the memory of calculator by .clean() method.

        Raises:
            ZeroDivisionError: If division by zero occured.

        Examples:
            >>> print(FractionCalculator().calculate())
            '1'

            >>> x = FractionCalculator().add([QNumber("3"), QNumber("4"), QNumber("5")], [QNumber("6"), QNumber("8"), QNumber("10")])
            >>> print(x.calculate())
            '1/8'
        """

        numerator: QNumber = qprod(self.numerator)
        denominator: QNumber = qprod(self.denominator) 

        result: QNumber = numerator / denominator

        self.clean()

        return result