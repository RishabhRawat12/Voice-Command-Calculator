"""
Converts natural language voice input into a valid math expression.
Grammar is intentionally limited for reliability.
"""

import re
from utils.helpers import words_to_number

def process_input(text):
    text = text.lower()

    # Normalize Unicode operators
    text = text.replace("×", "*").replace("÷", "/")

    # Handle spoken 'x' as multiplication
    text = re.sub(r"\b(\d+)\s*x\s*(\d+)\b", r"\1 * \2", text)

    # Natural language replacements
    replacements = {
        "square root of": "sqrt ",
        "cube root of": "cbrt ",
        "square of": "square ",
        "cube of": "cube ",

        "plus": "+",
        "minus": "-",
        "times": "*",
        "multiplied by": "*",
        "divided by": "/",
        "modulus": "%",
        "power": "^",
        "sum of": "(",
        "difference of": "(",
        " and ": "+"
    }

    for key, value in replacements.items():
        text = text.replace(key, value)

    if "(" in text:
        text += ")"

    tokens = text.split()
    output = []
    buffer = []

    for token in tokens:
        if token.isalpha() and token not in {"sqrt", "cbrt", "square", "cube"}:
            buffer.append(token)
        else:
            if buffer:
                number = words_to_number(buffer)
                if number is None:
                    raise ValueError("Missing or invalid number. Please say a number after the operation.")
                output.append(str(number))
                buffer.clear()
            output.append(token)

    if buffer:
        number = words_to_number(buffer)
        if number is None:
            raise ValueError("Missing or invalid number. Please say a number after the operation.")
        output.append(str(number))

    spaced_expression = " ".join(output)

    valid_tokens = re.findall(
        r"\d+\.\d+|\d+|sqrt|cbrt|square|cube|[+\-*/%^()]",
        spaced_expression
    )

    if not valid_tokens:
        raise ValueError("Could not parse input")

    return "".join(valid_tokens)
