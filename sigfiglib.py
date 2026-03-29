"""
sigfiglib.py

A simple library for significant-figure calculations.

Features:
- Count significant figures
- Count decimal places
- Round to significant figures
- Apply sig-fig rules for +, -, *, /

Notes:
- Whole numbers like 1200 are naturally ambiguous in sig-fig problems.
- Decimal numbers like 1.230 preserve trailing zeros as significant.
"""

from dataclasses import dataclass
from math import floor, log10


@dataclass
class CalculationResult:
    input_a: str
    input_b: str
    operation: str
    value_a: float
    value_b: float
    raw_result: float
    rounded_result: str
    explanation: str
    sig_figs_a: int
    sig_figs_b: int


def normalize_operation(operation: str) -> str:
    if operation == "*":
        return "×"
    if operation == "/":
        return "÷"
    return operation


def parse_number(text: str) -> float:
    text = text.strip()
    if not text:
        raise ValueError("Empty input is not allowed.")
    try:
        return float(text)
    except ValueError as exc:
        raise ValueError(f"Invalid number: {text}") from exc


def split_scientific_notation(text: str) -> str:
    text = text.strip().lower()
    if "e" in text:
        return text.split("e", 1)[0]
    return text


def remove_sign(text: str) -> str:
    text = text.strip()
    if text.startswith(("+", "-")):
        return text[1:]
    return text


def count_sig_figs(text: str) -> int:
    text = split_scientific_notation(text)
    text = remove_sign(text)

    if not text:
        return 0

    if "." in text:
        digits = text.replace(".", "")
        digits = digits.lstrip("0")
        return len(digits) if digits.isdigit() else 0

    digits = text.lstrip("0").rstrip("0")
    return len(digits) if digits.isdigit() else 0


def decimal_places(text: str) -> int:
    text = split_scientific_notation(text)
    text = remove_sign(text)

    if "." not in text:
        return 0

    return len(text.split(".", 1)[1])


def round_to_sig_figs(value: float, sig_figs: int) -> float:
    if sig_figs <= 0:
        raise ValueError("sig_figs must be at least 1.")

    if value == 0:
        return 0.0

    power = floor(log10(abs(value)))
    factor = 10 ** (power - sig_figs + 1)
    return round(value / factor) * factor


def format_sig_fig_value(value: float, sig_figs: int) -> str:
    if value == 0:
        return "0"
    return f"{value:.{sig_figs}g}"


def format_decimal_places(value: float, places: int) -> str:
    return f"{value:.{places}f}"


def apply_operation(a: float, b: float, operation: str) -> float:
    operation = normalize_operation(operation)

    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "×":
        return a * b
    if operation == "÷":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b

    raise ValueError(f"Unsupported operation: {operation}")


def calculate_with_sig_figs(a_text: str, b_text: str, operation: str) -> CalculationResult:
    operation = normalize_operation(operation)

    a_value = parse_number(a_text)
    b_value = parse_number(b_text)
    raw_result = apply_operation(a_value, b_value, operation)

    sig_a = count_sig_figs(a_text)
    sig_b = count_sig_figs(b_text)

    if operation in ("×", "÷"):
        result_sig_figs = min(sig_a, sig_b)
        rounded_value = round_to_sig_figs(raw_result, result_sig_figs)
        rounded_text = format_sig_fig_value(rounded_value, result_sig_figs)
        explanation = (
            f"For multiplication/division, the result keeps the smaller number of "
            f"significant figures: min({sig_a}, {sig_b}) = {result_sig_figs}."
        )
    else:
        decimals_a = decimal_places(a_text)
        decimals_b = decimal_places(b_text)
        result_decimals = min(decimals_a, decimals_b)
        rounded_value = round(raw_result, result_decimals)
        rounded_text = format_decimal_places(rounded_value, result_decimals)
        explanation = (
            f"For addition/subtraction, the result keeps the smaller number of "
            f"decimal places: min({decimals_a}, {decimals_b}) = {result_decimals}."
        )

    return CalculationResult(
        input_a=a_text,
        input_b=b_text,
        operation=operation,
        value_a=a_value,
        value_b=b_value,
        raw_result=raw_result,
        rounded_result=rounded_text,
        explanation=explanation,
        sig_figs_a=sig_a,
        sig_figs_b=sig_b,
    )