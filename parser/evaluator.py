"""
Safe mathematical expression evaluator using stacks.
Supports binary and unary operations.
"""

import re
import math

# Operator precedence and execution logic
# Unary operators expect ONE operand
OPERATORS = {
    "+": (1, "binary", lambda a, b: a + b),
    "-": (1, "binary", lambda a, b: a - b),
    "*": (2, "binary", lambda a, b: a * b),
    "/": (2, "binary", lambda a, b: a / b),
    "%": (2, "binary", lambda a, b: a % b),
    "^": (3, "binary", lambda a, b: a ** b),

    # Unary operators
    "sqrt": (4, "unary", lambda a: math.sqrt(a)),
    "cbrt": (4, "unary", lambda a: a ** (1 / 3)),
    "square": (4, "unary", lambda a: a ** 2),
    "cube": (4, "unary", lambda a: a ** 3),
}

def tokenize(expression):
    """Splits expression into valid tokens."""
    return re.findall(
        r"\d+\.\d+|\d+|sqrt|cbrt|square|cube|[+\-*/%^()]",
        expression
    )

def infix_to_postfix(tokens):
    """Converts infix notation to postfix notation."""
    stack = []
    output = []

    for token in tokens:
        if re.match(r"^\d+(\.\d+)?$", token):
            output.append(token)

        elif token in OPERATORS:
            while (
                stack and stack[-1] in OPERATORS and
                OPERATORS[stack[-1]][0] >= OPERATORS[token][0]
            ):
                output.append(stack.pop())
            stack.append(token)

        elif token == "(":
            stack.append(token)

        elif token == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if not stack:
                raise ValueError("Mismatched parentheses")
            stack.pop()

    while stack:
        if stack[-1] == "(":
            raise ValueError("Mismatched parentheses")
        output.append(stack.pop())

    return output

def evaluate_postfix(postfix):
    """Evaluates a postfix expression safely."""
    stack = []

    for token in postfix:
        if re.match(r"^\d+(\.\d+)?$", token):
            stack.append(float(token))

        elif token in OPERATORS:
            precedence, op_type, func = OPERATORS[token]

            if op_type == "unary":
                if not stack:
                    raise ValueError(f"Missing operand for {token}")
                a = stack.pop()
                stack.append(func(a))

            else:  # binary operator
                if len(stack) < 2:
                    raise ValueError(f"Invalid expression near '{token}'")
                b = stack.pop()
                a = stack.pop()

                if token == "/" and b == 0:
                    raise ZeroDivisionError("Division by zero")

                stack.append(func(a, b))

        else:
            raise ValueError(f"Unknown token '{token}'")

    if len(stack) != 1:
        raise ValueError("Invalid expression format")

    return stack[0]

def evaluate_expression(expression):
    """Public entry point for evaluation."""
    if not expression:
        raise ValueError("Empty expression")

    tokens = tokenize(expression)
    postfix = infix_to_postfix(tokens)
    return evaluate_postfix(postfix)
