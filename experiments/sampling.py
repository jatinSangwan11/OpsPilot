"""Module 1.2, Experiment 2: sampling from synthetic vocabulary logits."""

import math


def display(probabilities: list[float]) -> None:
    for probability in probabilities:
        print(probability)


def _validate_logits(logits: list[float]) -> None:
    """Require non-empty, finite int/float logits, excluding booleans."""
    if not logits:
        raise ValueError("logits list is empty")

    for logit in logits:
        if isinstance(logit, bool) or not isinstance(logit, (int, float)):
            raise TypeError("invalid number")

        if not math.isfinite(logit):
            raise ValueError("logits must contain only finite numbers")


def softmax(logits: list[float]) -> list[float]:
    """Return probabilities in input order for non-empty, finite logits.

    Raise ValueError for empty input or non-finite logits.
    Preserve the input and subtract the maximum before exponentiation.
    """
    _validate_logits(logits)
    probabilities: list[float] = []
    maximum_logit = max(logits)

    shifted_logits = [logit - maximum_logit for logit in logits]

    # fsum reduces rounding error when combining floating-point values.
    exponentials = [math.exp(logit) for logit in shifted_logits]
    total = math.fsum(exponentials)

    for value in exponentials:
        probabilities.append(value / total)

    return probabilities


def greedy_decode(logits: list[float]) -> int:
    """Return the highest-logit index, choosing the lowest index on ties.

    Validate inputs like softmax without modifying them or computing probabilities.
    """
    _validate_logits(logits)
    best_index = 0
    for index in range(1, len(logits)):
        if logits[index] > logits[best_index]:
            best_index = index
    return best_index


if __name__ == "__main__":
    probabilities = softmax([1000, 1001, 1002])
    display(probabilities)
