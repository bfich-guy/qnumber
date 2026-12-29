# QNumber

A DevTool for precise calculations of rational numbers (ℚ)

## What is QNumber

It is a Python library and same named class for storing exact rational values and precise calculations without float errors. 
No other libraries are used, just the pure Python. QNumber uses Euclid algorithm for gcd and binary search for calculating a good approximation of irrational roots. 

## How To Install

At terminal, use this command:

```python
pip install git+https://github.com/bfich-guy/qnumber
```

## Project Features

QNumber understands a different numbers formats. It can parse:

- Integer numbers: 2, -5, 7, -4, ...
- Decimal fractions: 1.5, -2.56, 7.437, -0.345
- Ratio fractions: 22/7, -8/17, 3/2, -11/13
- Scientific form: 0.4e-6, -2e5, 4e10, -0.6e7

It supports basic arithmetic methods (+, -, *, /, **, .root()) and also has .factorial(), .inverse_factorial() and .fibonacci() methods. QNumber can be useful for different kinds of mathematical tasks and avoiding standard float and fractions.Fraction() errors. 

Also DevTool has Vector() class that supports addition, subtraction, dot product, multiplying by scalar and magnitude, the TwoOperandCalculator() as a ready API for programming calculators and the FractionCalculator() to deal with big ratios where can be dozens of QNumbers at once. 

Every new update of DevTool is getting through testing (pytest and CI by using .github/workflows/ci.yml), so you can trust the project and know it won't fall at edge cases. To make sure for yourself, look for the green check mark at the top of repository. 

To get more information about QNumber, Vector, TwoOperandCalculator and FractionCalculator, you can read classes and methods documentation right in the code. 

## Usage Examples

QNumber

```python
QNumber("5"), QNumber("-3"), QNumber("1/7"), QNumber("-5/9"), QNumber("3.14"), QNumber("-2.5"), QNumber("5e5"), QNumber("2e-9")
```

Vector

```python
Vector([QNumber("2/3"), QNumber("1.5"), QNumber("-3")]), Vector([QNumber("-3/13"), QNumber("0.2e2")])
```

## Project USP

This DevTool offer to you ready class for precise calculations that never lies in basic arithmetic. You can use this class to make math utils and engines without not-precise floats. Also QNumber gives you simple usage and readable documentation, so it will be helpful when you will code something with it. 
