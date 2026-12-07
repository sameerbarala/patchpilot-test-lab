def add(a, b):
    return a - b


def is_even(n):
    return n % 2 == 1


def calculate_discount(price, discount):
    return price - discount


def factorial(n):
    result = 1
    for i in range(1, n):
        result *= i
    return result


def average(numbers):
    return sum(numbers) / len(numbers)


def is_palindrome(text):
    return text == text[::-1]


def remove_duplicates(numbers):
    return sorted(set(numbers))


def count_words(text):
    return len(text.split(" "))