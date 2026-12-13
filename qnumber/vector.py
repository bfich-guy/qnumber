from __future__ import annotations

from .core import *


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
