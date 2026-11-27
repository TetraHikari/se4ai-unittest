"""Unit tests for rational.py.

Add your tests here: at least one for every public method of Rational.
"""
import pytest

from rational import IllegalRationalError, Rational


# --- constructor -------------------------------------------------------------

def test_add():
    x = Rational(1, 2)
    y = Rational(1, 4)

    result = x.add(y)

    assert result.numerator == 3
    assert result.denominator == 4


def test_default_is_zero():
    r = Rational()
    assert r.numerator == 0
    assert r.denominator == 1


def test_whole_number_has_denominator_one():
    r = Rational(3)
    assert r.numerator == 3
    assert r.denominator == 1


def test_reduces_to_simplest_form():
    r = Rational(6, 8)
    assert r.numerator == 3
    assert r.denominator == 4


def test_negative_denominator_moves_sign_to_numerator():
    r = Rational(1, -2)
    assert r.numerator == -1
    assert r.denominator == 2


def test_both_negative_is_positive():
    r = Rational(-3, -4)
    assert r.numerator == 3
    assert r.denominator == 4


@pytest.mark.parametrize("numerator, denominator", [(-6, 8), (6, -8)])
def test_negative_fraction_is_reduced(numerator, denominator):
    r = Rational(numerator, denominator)
    assert r.numerator == -3
    assert r.denominator == 4


@pytest.mark.parametrize("denominator", [5, -5])
def test_zero_is_stored_as_zero_over_one(denominator):
    r = Rational(0, denominator)
    assert r.numerator == 0
    assert r.denominator == 1


def test_zero_denominator_is_rejected():
    with pytest.raises(IllegalRationalError):
        Rational(1, 0)


@pytest.mark.parametrize("numerator, denominator", [
    (1.5, 2),
    (1, 2.0),
    ("1", 2),
])
def test_non_int_is_rejected(numerator, denominator):
    with pytest.raises(TypeError):
        Rational(numerator, denominator)


# --- arithmetic --------------------------------------------------------------

def test_subtract():
    result = Rational(3, 4).subtract(Rational(1, 4))
    assert result == Rational(1, 2)


def test_multiply():
    result = Rational(2, 3).multiply(Rational(3, 4))
    assert result == Rational(1, 2)


def test_divide():
    result = Rational(1, 2).divide(Rational(3, 4))
    assert result == Rational(2, 3)


def test_divide_with_negative_divisor():
    result = Rational(1, 2).divide(Rational(-1, 4))
    assert result.numerator == -2
    assert result.denominator == 1


@pytest.mark.parametrize("method", ["add", "subtract", "multiply", "divide"])
def test_arithmetic_leaves_operands_unchanged(method):
    x = Rational(1, 2)
    y = Rational(3, 4)

    getattr(x, method)(y)

    assert (x.numerator, x.denominator) == (1, 2)
    assert (y.numerator, y.denominator) == (3, 4)


def test_arithmetic_returns_a_new_rational():
    x = Rational(1, 2)
    assert x.add(Rational(0)) is not x


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        Rational(1, 2).divide(Rational(0))


# --- equality and str --------------------------------------------------------

def test_equal_fractions():
    assert Rational(1, 2) == Rational(2, 4)


def test_different_fractions_are_not_equal():
    assert not Rational(1, 2) == Rational(1, 3)


@pytest.mark.parametrize("other", [0.5, "1/2", (1, 2), None, 1])
def test_not_equal_to_non_rational(other):
    assert not Rational(1, 2) == other
    assert Rational(1, 2) != other


def test_whole_number_not_equal_to_int():
    assert not Rational(1) == 1


@pytest.mark.parametrize("numerator, denominator, expected", [
    (1, 2, "1/2"),
    (-3, 4, "-3/4"),
    (3, -4, "-3/4"),
    (-2, 1, "-2"),
    (4, 2, "2"),
    (5, 1, "5"),
    (0, 1, "0"),
])
def test_str(numerator, denominator, expected):
    assert str(Rational(numerator, denominator)) == expected
