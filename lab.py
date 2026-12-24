"""Find UART clock divisors and baud error for an integer divider."""
import argparse
import json
import math
from pathlib import Path


def positive(*values):
    if any(x <= 0 for x in values):
        raise ValueError("positive values required")


def analyze(clock_hz, baud, oversample):
    positive(clock_hz, baud, oversample)
    ideal = clock_hz / (baud * oversample)
    choices = {max(1, int(ideal)), max(1, int(ideal) + 1)}
    d = min(choices, key=lambda n: abs(clock_hz / (oversample * n) - baud))
    actual = clock_hz / (oversample * d)
    return dict(divisor=d, actual_baud=actual, error_pct=100 * (actual / baud - 1))


EXAMPLE = {"clock_hz":16000000,"baud":115200,"oversample":16}


def self_test():
    result = analyze(**EXAMPLE)
    if result["divisor"] != 9:
        raise AssertionError(result)
    try:
        analyze(**{**EXAMPLE, **{"baud":0}})
    except ValueError:
        print("PASS: reference case and invalid input")
        return
    raise AssertionError("invalid input accepted")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", nargs="?", type=Path)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        self_test()
    else:
        try:
            data = json.loads(args.capture.read_text()) if args.capture else EXAMPLE
            print(json.dumps(analyze(**data), indent=2, allow_nan=False))
        except (ValueError, TypeError, OSError, ArithmeticError, IndexError, KeyError) as error:
            parser.error(str(error))
