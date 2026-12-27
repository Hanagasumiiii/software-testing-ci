import pytest
from calculator import Calculator


@pytest.fixture
def calc():
    return Calculator()


@pytest.mark.parametrize("a,b,total", [(2, 3, 5), (-4, 4, 0), (0.1, 0.2, 0.3)])
def test_add(calc, a, b, total):
    assert calc.add(a, b) == pytest.approx(total)


@pytest.mark.parametrize("a,b,result", [(8, 2, 4), (0, 5, 0), (-3, 2, -1.5)])
def test_divide(calc, a, b, result):
    assert calc.divide(a, b) == pytest.approx(result)


@pytest.mark.parametrize("a", [0, 1, -3])
def test_zero_divisor(calc, a):
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        calc.divide(a, 0)


@pytest.mark.parametrize("n,prime", [
    (-1, False), (0, False), (1, False), (2, True),
    (3, True), (4, False), (49, False), (97, True)
])
def test_prime(calc, n, prime):
    assert calc.is_prime_number(n) == prime
