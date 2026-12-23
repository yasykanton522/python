import string
from itertools import groupby



def count_vowels(text):
    vowels = "aeiouyаеёиоуыэюя"
    return sum(char in vowels for char in text.lower())



def find_common_elements(first, second):
    common = []
    for item in first:
        if item in second and item not in common:
            common.append(item)
    return common



def is_prime(number):
    if number < 2:
        return False
    for divider in range(2, int(number ** 0.5) + 1):
        if number % divider == 0:
            return False
    return True



def is_pangram(text):
    letters = set(text.lower())
    english = set(string.ascii_lowercase)
    russian = set("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")
    return english <= letters or russian <= letters



def group_by_length(words):
    groups = {}
    for word in words:
        groups.setdefault(len(word), []).append(word)
    return groups



def compress_string(text):
    result = ""
    for char, group in groupby(text):
        result += char + str(len(list(group)))
    return result if len(result) < len(text) else text



def is_strong_password(password):
    return (
        len(password) >= 8
        and any(c.isupper() for c in password)
        and any(c.islower() for c in password)
        and any(c.isdigit() for c in password)
        and any(c in string.punctuation for c in password)
    )



def flatten_list(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result



def word_frequency(text):
    frequency = {}
    for word in text.lower().split():
        word = word.strip(string.punctuation + "«»—–…“”„")
        if word:
            frequency[word] = frequency.get(word, 0) + 1
    return frequency



def divide_elements(numbers, divider):
    if divider == 0:
        raise ValueError("Делить на ноль нельзя")
    return [number / divider for number in numbers]