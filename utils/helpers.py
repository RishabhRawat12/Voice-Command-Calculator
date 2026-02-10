"""
Helper functions shared across the project.
"""

NUMBER_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3,
    "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9,
    "ten": 10, "twenty": 20,
    "thirty": 30, "forty": 40, "fifty": 50
}

def words_to_number(words):
    """
    Converts a list of number words into a numeric value.
    Example: ["twenty", "five"] -> 25
    """
    total = 0
    valid = False

    for word in words:
        if word in NUMBER_WORDS:
            total += NUMBER_WORDS[word]
            valid = True

    return total if valid else None
