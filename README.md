# QNumber

A DevTool for precise calculations of rational numbers (ℚ)

## What is QNumber

It is a Python library and same named class for storing exact rational values and precise calculations without float errors. 
No other libraries are used, just the pure Python. QNumber uses Euclid algorithm for gcd and binary search for calculating a good approximation of irrational roots. 

## How To Install

At terminal, use this command:

```python
pip install qnumber
```

## Project Features

1. QNumber understands a different numbers formats. It can parse:

- Integer numbers: 2, -5, 7, -4, ...
- Decimal fractions: 1.5, -2.56, 7.437, -0.345
- Ratio fractions: 22/7, -8/17, 3/2, -11/13
- Scientific form: 0.4e-6, -2e5, 4e10, -0.6e7

2. QNumber library has class Vector, probability and arithmetic functions, which makes it useful DevTool for solving math problems. QNumber can calculate: 

- Sum and product of array
- Solve quadratic equations (and even return only roots with given sign)
- Expected value (value can be powered at any integer QNumber)
- Dispersion
- Binomial coefficient
- Bernoully probability (supports only p, only q and both)

## Usage Examples

QNumber

```python
# Init

QNumber("5"), QNumber("-3"), QNumber("1/7"), QNumber("-5/9"), QNumber("3.14"), QNumber("-2.5"), QNumber("5e5"), QNumber("2e-9")


# Arithmetic operations (+, -, *, /, ^, √)

QNumber("13/3") + QNumber("2/3") == Qnumber("5")

QNumber("3.14") - QNumber("3.14") == QNumber("0")

QNumber("-1/3") * QNumber("-3") == QNumber("1")

QNumber("-1/6") / QNumber("1/3") == QNumber("-1/2")

QNumber("5/9") ** QNumber("2") == QNumber("25/81")

QNumber("64").sqrt() == QNumber("8")

QNumber("-64").cbrt() == QNumber("-4")

QNumber("10e10").root(10) == QNumber("10")


# Extra math methods

QNumber("5").factorial() == QNumber("120")

QNumber("120").inverse_factorial() == QNumber("5")

QNumber("5").fibonacci() == QNumber("8")

QNumber("-3").is_Z() == True

QNumber("-3").is_N() == False
```

Vector

```python
# Init

Vector([QNumber("2/3"), QNumber("1.5"), QNumber("-3")]), Vector([QNumber("-3/13"), QNumber("0.2e2")])


# Vector operations

Vector([QNumber("6/7"), QNumber("-7/3"), QNumber("3")]) +
Vector([QNumber("-1/2"), QNumber("3/5"), QNumber("3")]) =
Vector([QNumber("5/14"), QNumber("-26/15"), QNumber("6")])


Vector([QNumber("-10/9"), QNumber("9/4"), QNumber("0")]) -
Vector([QNumber("4/7"), QNumber("-3"), QNumber("-1")]) =
Vector([QNumber("-106/63"), QNumber("21/4"), QNumber("1")])


Vector([QNumber("-3/2"), QNumber("2/5"), QNumber("9/10")]) @
Vector([QNumber("-2/3"), QNumber("-3/10"), QNumber("8/11")]) =
QNumber("422/275")


Vector([QNumber("7/11"), QNumber("-1"), QNumber("5/8")]) *
QNumber("11") = 
Vector([QNumber("7"), QNumber("-11"), QNumber("55/8")])


Vector([QNumber("3"), QNumber("4"), QNumber("12")]).magnitude()
QNumber("13")
```

Math utils

```python
# Arithmetic tools

qsum([QNumber("-10.5"), QNumber("3/2"), QNumber("5e2")])
QNumber("491")

qprod([QNumber("2"), QNumber("0.5"), QNumber("50e-1")])
QNumber("5")

solve_quadratic_equation(QNumber("1"), QNumber("5"), QNumber("-6"))
[QNumber("-6"), QNumber("1")]


# Probability and statistics

get_expected_value([QNumber("4"), QNumber("10")], [QNumber("0.75"), QNumber("0.25")])
QNumber("5.5")

get_dispersion([QNumber("2"), QNumber("-8"), QNumber("14")], [QNumber("0.25"), QNumber("0.5"), QNumber("0.25")])
QNumber("82")

get_binomial_coefficient(QNumber("5"), QNumber("3"))
QNumber("10")

get_bernoulli_probability(QNumber("5"), QNumber("3"), p=QNumber("1/6"))
QNumber("125/3888")
```

## Project USP

This DevTool offers to you ready class for precise calculations that never lies in basic arithmetic. You can use this class to make math utils and engines without not-precise floats. Also QNumber gives you simple usage and readable documentation, so it will be helpful when you will code something with it. 
