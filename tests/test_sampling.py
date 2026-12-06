"""Stable softmax, greedy decoding and shared numeric contract tests."""

import math
from decimal import Decimal

import pytest

from experiments.sampling import greedy_decode, softmax


def test_softmax_preserves_order_input_and_probability_distribution(capsys):
    logits = [4.0, 3.5, 2.0, 1.0, -2.0]
    original = logits.copy()

    probabilities = softmax(logits)

    assert len(probabilities) == len(logits)
    assert logits == original
    assert all(math.isfinite(p) and 0 <= p <= 1 for p in probabilities)
    assert math.fsum(probabilities) == pytest.approx(1.0)
    assert all(a > b for a, b in zip(probabilities, probabilities[1:]))
    assert capsys.readouterr().out == ""


def test_large_logits_have_expected_probabilities_without_overflow():
    assert softmax([1000.0, 1001.0, 1002.0]) == pytest.approx(
        [0.09003057317038046, 0.24472847105479764, 0.6652409557748218]
    )


def test_constant_shift_preserves_probabilities():
    logits = [4.0, -2.0, 3.5, 1.0, 2.0]

    assert softmax([value + 1000.0 for value in logits]) == pytest.approx(
        softmax(logits), rel=1e-12, abs=1e-15
    )


@pytest.mark.parametrize(
    ("logits", "expected"),
    [
        ([42.0], [1.0]),
        ([0.0, 0.0], [0.5, 0.5]),
        ([-1000.0, -1000.0], [0.5, 0.5]),
        ([-10000.0, 0.0], [0.0, 1.0]),
        ([0, 0.0], [0.5, 0.5]),
    ],
)
def test_small_and_extreme_distributions(logits, expected):
    assert softmax(logits) == pytest.approx(expected)


@pytest.mark.parametrize("decode", [softmax, greedy_decode])
def test_empty_input_is_rejected(decode):
    with pytest.raises(ValueError, match="empty"):
        decode([])


@pytest.mark.parametrize("invalid", [math.inf, -math.inf, math.nan])
@pytest.mark.parametrize("decode", [softmax, greedy_decode])
def test_non_finite_logits_are_rejected(invalid, decode):
    with pytest.raises(ValueError, match="finite"):
        decode([0.0, invalid])


@pytest.mark.parametrize("invalid", [True, False, "1.0", None, Decimal("1.0")])
@pytest.mark.parametrize("decode", [softmax, greedy_decode])
def test_unsupported_logit_types_are_rejected(invalid, decode):
    with pytest.raises(TypeError):
        decode([0.0, invalid])


@pytest.mark.parametrize(
    ("logits", "expected_id"),
    [
        ([4.0, 3.5, 2.0, 1.0, -2.0], 0),
        ([1.0, 4.0, 2.0], 1),
        ([1000.0, 1001.0, 1002.0], 2),
        ([-5.0, -2.0, -3.0], 1),
        ([1.0, 4.0, 4.0], 1),
        ([2.0, 2.0, 2.0], 0),
        ([42.0], 0),
    ],
)
def test_greedy_selects_highest_logit_with_lowest_index_tie_break(logits, expected_id):
    assert greedy_decode(logits) == expected_id


def test_greedy_preserves_input_and_does_not_print(capsys):
    logits = [1.0, 4.0, 2.0]
    original = logits.copy()

    greedy_decode(logits)

    assert logits == original
    assert capsys.readouterr().out == ""
