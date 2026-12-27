from math import isqrt


class Calculator:
    def add(self, a, b):
        return a + b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    def is_prime_number(self, n):
        if n < 2:
            return False
        return all(n % k != 0 for k in range(2, isqrt(n) + 1))
