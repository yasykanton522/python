import unittest

import pytest

from lab4 import (
    compress_string,
    count_vowels,
    divide_elements,
    find_common_elements,
    flatten_list,
    group_by_length,
    is_pangram,
    is_prime,
    is_strong_password,
    word_frequency,
)



class TestCountVowels(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("bcd фхч"), 0)

    def test_mixed_case(self):
        self.assertEqual(count_vowels("AbEc ОкнО"), 4)

    def test_digits_and_punctuation(self):
        self.assertEqual(count_vowels("a1, e2! 345?"), 2)



class TestFindCommonElements(unittest.TestCase):
    def test_common(self):
        self.assertEqual(find_common_elements([3, 1, 2], [2, 3]), [3, 2])

    def test_different(self):
        self.assertEqual(find_common_elements([1, 2], [3, 4]), [])

    def test_empty(self):
        self.assertEqual(find_common_elements([], [1]), [])
        self.assertEqual(find_common_elements([], []), [])

    def test_duplicates(self):
        self.assertEqual(find_common_elements([1, 1, 2, 2], [2, 1, 1]), [1, 2])



class TestIsPrime(unittest.TestCase):
    def test_edge_cases(self):
        for number in (-7, 0, 1):
            self.assertFalse(is_prime(number))

    def test_primes(self):
        for number in (2, 3, 17, 7919, 104729):
            self.assertTrue(is_prime(number))

    def test_composite(self):
        for number in (4, 9, 100, 104730):
            self.assertFalse(is_prime(number))


# Задача 4 (pytest)
@pytest.mark.parametrize("text", [
    "The quick brown fox jumps over the lazy dog",
    "Съешь же ещё этих мягких французских булок, да выпей чаю",
    "The quick brown fox jumps over the lazy dog!!! @#$ 123",
])
def test_pangram(text):
    assert is_pangram(text)


@pytest.mark.parametrize("text", [
    "The quick brown fox jumps over the dog",
    "",
    "!@#$%^&* 12345",
])
def test_not_pangram(text):
    assert not is_pangram(text)


# Задача 5 (pytest)
@pytest.mark.parametrize("words, expected", [
    (["a", "bb", "c", "ddd"], {1: ["a", "c"], 2: ["bb"], 3: ["ddd"]}),
    (["cat", "dog"], {3: ["cat", "dog"]}),
    ([], {}),
    (["", "a", ""], {0: ["", ""], 1: ["a"]}),
])
def test_group_by_length(words, expected):
    assert group_by_length(words) == expected


# Задача 6 (unittest)
class TestCompressString(unittest.TestCase):
    def test_repeats(self):
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")

    def test_no_repeats(self):
        self.assertEqual(compress_string("abc"), "abc")

    def test_one_symbol(self):
        self.assertEqual(compress_string("a"), "a")
        self.assertEqual(compress_string("aaaaa"), "a5")

    def test_empty(self):
        self.assertEqual(compress_string(""), "")


# Задача 7 (pytest)
def test_valid_password():
    assert is_strong_password("Qwerty1!")


@pytest.mark.parametrize("password", [
    "Qw1!",        # слишком короткий
    "qwerty1!",    # нет заглавной
    "QWERTY1!",    # нет строчной
    "Qwerty!!",    # нет цифры
    "Qwerty12",    # нет спецсимвола
])
def test_weak_password(password):
    assert not is_strong_password(password)


# Задача 8 (pytest)
@pytest.mark.parametrize("items, expected", [
    ([1, 2, 3], [1, 2, 3]),
    ([1, [2, [3, 4], 5], 6], [1, 2, 3, 4, 5, 6]),
    ([[[[[1]]]]], [1]),
    ([1, [], [2, []]], [1, 2]),
    ([], []),
])
def test_flatten_list(items, expected):
    assert flatten_list(items) == expected


# Задача 9 (pytest с фикстурами)
@pytest.fixture
def case_text():
    return "Cat cat CAT dog"


@pytest.fixture
def punctuation_text():
    return "Привет, мир! «Привет» — мир..."


def test_word_case(case_text):
    assert word_frequency(case_text) == {"cat": 3, "dog": 1}


def test_word_punctuation(punctuation_text):
    assert word_frequency(punctuation_text) == {"привет": 2, "мир": 2}


def test_word_empty():
    assert word_frequency("") == {}


# Задача 10 (pytest)
@pytest.mark.parametrize("numbers, divider, expected", [
    ([10, 20], 2, [5, 10]),
    ([-10, 20], -5, [2, -4]),
    ([1.5, 3.0], 0.5, [3, 6]),
])
def test_divide(numbers, divider, expected):
    assert divide_elements(numbers, divider) == pytest.approx(expected)


def test_divide_by_zero():
    with pytest.raises(ValueError, match="ноль"):
        divide_elements([1, 2], 0)