from decimal import Decimal
from fractions import Fraction

# decimal example
decimal_num1 = Decimal('10.5')
decimal_num2 = Decimal('2.5')
print("Decimal addition:", decimal_num1 + decimal_num2)
print("Decimal division:", decimal_num1 / decimal_num2)
print("Decimal square root of 100:", decimal_num1.sqrt())

# fractions example
fraction_num1 = Fraction(1, 2)
fraction_num2 = Fraction(3, 4)
print("Fraction addition:", fraction_num1 + fraction_num2)
print("Fraction multiplication:", fraction_num1 * fraction_num2)
print("Fraction reciprocal of 1/2:", fraction_num1.reciprocal())
