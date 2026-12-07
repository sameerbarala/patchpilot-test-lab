from utils import (
    add,
    is_even,
    calculate_discount,
    factorial,
    average,
    is_palindrome,
    remove_duplicates,
    count_words,
)


def test_add_zero():
    assert add(5, 0) == 5


def test_is_even_returns_boolean():
    assert isinstance(is_even(4), bool)


def test_discount_zero():
    assert calculate_discount(100, 0) == 100


def test_factorial_zero():
    assert factorial(0) == 1


def test_average():
    assert average([10, 20, 30]) == 20


def test_palindrome():
    assert is_palindrome("madam") is True


def test_remove_duplicates():
    assert remove_duplicates([1, 1, 2]) == [1, 2]


def test_count_words():
    assert count_words("Hello World") == 2