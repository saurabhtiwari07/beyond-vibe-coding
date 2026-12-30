"""Acceptance tests for the approved examination eligibility requirements.

Expected results are literal, independently specified acceptance examples.
Only the public function, its signature, and its docstring are examined;
no implementation source is read. Obtain human approval before execution.
"""

import inspect
import re
from decimal import Decimal
from fractions import Fraction
from typing import get_type_hints

import pytest

from attendance import eligible


# FR2.5, NFR3.2: semantic clues, not prescribed error-message templates.
# Different wording is accepted. Human review resolves genuinely equivalent
# wording not captured here and confirms that the message is not misleading.
INTEGER = (
    r"\b(?:int(?:s|egers?)?|integral|whole[ -]numbers?)\b",
)
BOOLEAN = INTEGER + (
    r"\bbool(?:s|ean(?:s)?)?\b",
    r"\b(?:true|false)\b.*\b(?:invalid|not allowed|not accepted)\b",
)
TOTAL_ZERO = (
    r"\b(?:positive|non[ -]?zero|division by zero)\b",
    r"\b(?:total|denominator|classes|count)\b.*\b(?:zero|0)\b",
    r"\b(?:zero|0)\b.*\b(?:invalid|not allowed|not accepted)\b",
    r"\b(?:invalid|cannot be|must not be)\b.*\b(?:zero|0)\b",
    r">\s*0\b|(?:>=|≥)\s*1\b",
    r"\b(?:at least|minimum(?: of)?)\s+(?:one|1)\b",
    r"\b(?:greater|more|larger) than\s+(?:zero|0)\b",
)
NONNEGATIVE = (
    r"\bnon[ -]?negative\b",
    r"\b(?:attended|attendance|total|classes|count)\b.*\bnegative\b",
    r"\bnegative\b.*\b(?:not allowed|invalid|not accepted|count|"
    r"attendance|attended|total|classes)\b",
    r"\b(?:cannot be|must not be|no)\s+negative\b",
    r"(?:>=|≥)\s*0\b",
    r"\b(?:at least|minimum(?: of)?|no less than)\s+(?:zero|0)\b",
    r"\b(?:less|smaller|below)\s+(?:than\s+)?(?:zero|0)\b",
    r"\b(?:zero|0)\s+or\s+(?:positive|greater|more)\b",
    r"\bpositive\s+or\s+(?:zero|0)\b",
    r"\bbetween\s+(?:zero|0)\s+and\b",
    r"\b(?:zero|0)\b\s*(?:<=|≤)",
    r"\[\s*0\s*,",
    r"\b(?:signed value|minus sign)\b",
)
TOTAL_NEGATIVE = TOTAL_ZERO + NONNEGATIVE
ABOVE_TOTAL = (
    r"\b(?:exceed\w*|surpass\w*|upper (?:bound|limit))\b",
    r"\b(?:more|greater|larger|less|smaller)\b.*\bthan\b.*"
    r"\b(?:total|held|scheduled|offered|available|attended|"
    r"number of classes)\b",
    r"\b(?:at most|no more than|maximum|not above)\b.*"
    r"\b(?:total|held|scheduled|offered|available|attended|"
    r"number of classes)\b",
    r"\b(?:between|range|bounded)\b.*\b(?:total|attended)\b",
    r"\b(?:attended|attendance)\b.*(?:<=|≤|>)\s*total\b",
    r"\btotal\b.*(?:>=|≥|<)\s*attended\b",
    r"(?:<=|≤)\s*total\b",
    r"\[\s*0\s*,\s*total\s*\]",
)


def assert_constraint_message(error, *constraints):
    """Check that a ValueError communicates a violated constraint."""
    message = str(error).strip()
    assert message, "ValueError must include a descriptive message"
    normalized = " ".join(message.split())
    assert any(
        re.search(pattern, normalized, flags=re.IGNORECASE)
        for constraint in constraints
        for pattern in constraint
    ), "ValueError does not identify an expected constraint: {!r}".format(
        message
    )


def test_public_signature_fr1_1_nfr1_2():
    """FR1.1, NFR1.2: public module, function signature, and type hints."""
    signature = inspect.signature(eligible)
    assert eligible.__name__ == "eligible"
    assert tuple(signature.parameters) == ("attended", "total")
    for parameter in signature.parameters.values():
        assert parameter.kind is inspect.Parameter.POSITIONAL_OR_KEYWORD
        assert parameter.default is inspect.Parameter.empty
    # Resolve postponed annotations without requiring a particular syntax.
    assert get_type_hints(eligible) == {
        "attended": int,
        "total": int,
        "return": bool,
    }


@pytest.mark.parametrize(
    "attended, total, expected",
    [
        pytest.param(0, 10, False, id="FR3.1-zero-attendance"),
        pytest.param(0, 1, False, id="FR3.1-minimum-total-zero-attended"),
        pytest.param(1, 2, False, id="FR1.5-half"),
        pytest.param(2, 3, False, id="FR1.5-below-three-quarters"),
        pytest.param(74, 100, False, id="FR1.5-below-threshold"),
        pytest.param(75, 100, True, id="FR1.4-FR3.3-exact-threshold"),
        pytest.param(3, 4, True, id="FR1.4-FR3.3-exact-fraction"),
        pytest.param(6, 8, True, id="FR1.4-FR3.3-scaled-fraction"),
        pytest.param(76, 100, True, id="FR1.4-above-threshold"),
        pytest.param(4, 5, True, id="FR1.4-non-perfect-eligible"),
        pytest.param(10, 10, True, id="FR3.2-perfect"),
        pytest.param(1, 1, True, id="FR3.2-minimum-total-perfect"),
        pytest.param(0, 100, False, id="FR3.1-zero-large-total"),
        pytest.param(99, 100, True, id="FR1.4-near-perfect"),
    ],
)
def test_eligibility_fr1_2_fr1_4_fr1_5_fr3(attended, total, expected):
    """FR1.1, FR1.2, FR1.4, FR1.5, FR2.1-FR2.3, FR3.1-FR3.3.

    NFR2.2: valid scenarios and boundaries.
    """
    # Identity checks also reject integer 0/1 or other truthy/falsy results.
    assert eligible(attended, total) is expected


@pytest.mark.parametrize(
    "attended, total, expected",
    [
        pytest.param(1499, 2000, False, id="FR1.3-74.95-percent"),
        pytest.param(1500, 2000, True, id="FR1.3-exact-75-percent"),
        pytest.param(1501, 2000, True, id="FR1.3-75.05-percent"),
        pytest.param(749999, 1000000, False, id="FR1.3-very-close-below"),
        pytest.param(750000, 1000000, True, id="FR1.3-exact-large-ratio"),
        pytest.param(750001, 1000000, True, id="FR1.3-very-close-above"),
    ],
)
def test_unrounded_threshold_fr1_3(attended, total, expected):
    """FR1.2-FR1.5, NFR2.2: no rounding at the threshold."""
    assert eligible(attended, total) is expected


def test_keyword_arguments_fr1_1():
    """FR1.1, FR1.2, FR1.4, FR1.5: public named-argument contract."""
    assert eligible(attended=3, total=4) is True
    assert eligible(total=4, attended=2) is False


@pytest.mark.parametrize("parameter", ["attended", "total"])
@pytest.mark.parametrize("value", [True, False], ids=["True", "False"])
def test_reject_boolean_fr2_1(parameter, value):
    """FR2.1, FR2.5, NFR1.3, NFR2.2, NFR3.1-NFR3.3."""
    # Valid range otherwise, except False as total, which is also zero.
    # Type rejection must be observable independently for True as total.
    if parameter == "attended":
        with pytest.raises(ValueError) as error:
            eligible(value, 4)
    else:
        with pytest.raises(ValueError) as error:
            eligible(0, value)
    if parameter == "total" and value is False:
        # Both constraints are violated; no validation order is specified.
        assert_constraint_message(error.value, BOOLEAN, TOTAL_ZERO)
    else:
        assert_constraint_message(error.value, BOOLEAN)


@pytest.mark.parametrize("parameter", ["attended", "total"])
@pytest.mark.parametrize(
    "value",
    [
        pytest.param(3.0, id="integral-float"),
        pytest.param(3.5, id="fractional-float"),
        pytest.param(float("nan"), id="nan"),
        pytest.param(float("inf"), id="infinity"),
        pytest.param("3", id="numeric-string"),
        pytest.param("invalid", id="non-numeric-string"),
        pytest.param(None, id="none"),
        pytest.param(b"3", id="bytes"),
        pytest.param([3], id="list"),
        pytest.param((3,), id="tuple"),
        pytest.param({"value": 3}, id="dict"),
        pytest.param({3}, id="set"),
        pytest.param(3 + 0j, id="complex"),
        pytest.param(Decimal("3"), id="decimal"),
        pytest.param(Fraction(3, 1), id="fraction"),
        pytest.param(object(), id="arbitrary-object"),
    ],
)
def test_reject_non_integer_fr2_1_fr2_4(parameter, value):
    """FR2.1, FR2.4, FR2.5, NFR1.3, NFR2.2, NFR3.1-NFR3.3."""
    if parameter == "attended":
        with pytest.raises(ValueError) as error:
            eligible(value, 4)
    else:
        with pytest.raises(ValueError) as error:
            eligible(0, value)
    assert_constraint_message(error.value, INTEGER)


class NumericConversionProbe:
    """A non-integer object that records attempted numeric conversions."""

    def __init__(self):
        self.calls = []

    def __int__(self):
        self.calls.append("int")
        return 3

    def __index__(self):
        self.calls.append("index")
        return 3

    def __float__(self):
        self.calls.append("float")
        return 3.0


@pytest.mark.parametrize("parameter", ["attended", "total"])
def test_no_numeric_coercion_fr2_4_nfr3_1(parameter):
    """FR2.1, FR2.4, FR2.5, NFR1.3, NFR2.2, NFR3.1-NFR3.3."""
    value = NumericConversionProbe()
    if parameter == "attended":
        with pytest.raises(ValueError) as error:
            eligible(value, 4)
    else:
        with pytest.raises(ValueError) as error:
            eligible(0, value)
    assert value.calls == []
    assert_constraint_message(error.value, INTEGER)


@pytest.mark.parametrize(
    "attended, total, constraints",
    [
        pytest.param(0, 0, (TOTAL_ZERO,), id="FR2.2-both-zero"),
        pytest.param(1, 0, (TOTAL_ZERO, ABOVE_TOTAL), id="FR2.2-zero-total"),
        pytest.param(
            0, -1, (TOTAL_NEGATIVE, ABOVE_TOTAL), id="FR2.3-negative-total"
        ),
        pytest.param(
            1, -1, (TOTAL_NEGATIVE, ABOVE_TOTAL),
            id="FR2.3-positive-attended-negative-total",
        ),
        pytest.param(-1, 10, (NONNEGATIVE,), id="FR2.3-negative-attended"),
        pytest.param(
            -1, 1, (NONNEGATIVE,),
            id="FR2.3-negative-attended-minimum-total",
        ),
        pytest.param(11, 10, (ABOVE_TOTAL,), id="FR2.3-above-total"),
        pytest.param(2, 1, (ABOVE_TOTAL,), id="FR2.3-above-minimum-total"),
        pytest.param(
            -1, -1, (NONNEGATIVE, TOTAL_NEGATIVE), id="FR2.3-both-negative"
        ),
        pytest.param(
            -1, 0, (NONNEGATIVE, TOTAL_ZERO),
            id="FR2.2-FR2.3-negative-attended-zero-total",
        ),
    ],
)
def test_reject_invalid_values_fr2_2_fr2_3(attended, total, constraints):
    """FR2.2, FR2.3, FR2.5, NFR1.3, NFR2.2, NFR3.1-NFR3.3."""
    with pytest.raises(ValueError) as error:
        eligible(attended, total)
    # A message about any actual violation is sufficient in mixed cases.
    assert_constraint_message(error.value, *constraints)


def test_multiple_invalid_types_fr2_1_fr2_4():
    """FR2.1, FR2.4, FR2.5, NFR1.3, NFR2.2, NFR3.1-NFR3.3."""
    with pytest.raises(ValueError) as error:
        eligible("3", 4.0)
    assert_constraint_message(error.value, INTEGER)


def test_independent_calls_fr1_2():
    """FR1.2, FR1.4, FR1.5, FR2.3, FR2.5, NFR3.1-NFR3.3.

    Constraint 6: independent calls (observable behavior only).
    """
    assert eligible(3, 4) is True
    assert eligible(2, 4) is False
    with pytest.raises(ValueError) as error:
        eligible(5, 4)
    assert_constraint_message(error.value, ABOVE_TOTAL)
    assert eligible(3, 4) is True
    assert eligible(2, 4) is False


def test_docstring_fr4_1():
    """FR4.1: presence and objective documentation markers.

    Human review must confirm purpose, parameter meanings, both return
    outcomes, all ValueError conditions, and the fictional-policy disclaimer.
    No specific docstring format or literal sentence is required.
    """
    docstring = eligible.__doc__
    assert isinstance(docstring, str)
    assert docstring.strip()
    for identifier in ("attended", "total", "ValueError"):
        assert re.search(r"\b" + identifier + r"\b", docstring)

    # These semantic markers supplement, but do not replace, human review.
    assert re.search(
        r"\b(?:eligib\w*|qualif\w*|exam\w*)\b", docstring, re.IGNORECASE
    ), "Docstring should identify the function's purpose"
    assert re.search(
        r"\b(?:true|false|bool(?:ean)?|whether)\b", docstring, re.IGNORECASE
    ), "Docstring should describe the boolean result"
    assert re.search(
        r"\b(?:fiction\w*|hypothetical|illustrative|example|demo\w*|"
        r"workshop|simulated|notional|invented|made[ -]up)\b|"
        r"\bnot\b.*\b(?:actual|real|official)\b",
        " ".join(docstring.split()),
        re.IGNORECASE,
    ), "Docstring should identify the fictional workshop policy"


# MANUAL REVIEW / APPROVAL (not established by passing automated tests):
# FR4.1: verify all five documentation elements and their semantic accuracy.
# NFR1.1, NFR1.4: manual PEP 8, minimality, clarity, and readability review.
# NFR1.3: explicit runtime checks; NFR3.1: fail-fast/no coercion internally.
# FR2.5, NFR3.2: confirm actual messages identify the violated constraint;
#   semantic regexes are an automated screen, not a natural-language oracle.
# NFR2.1, NFR2.2: review traceability and adequacy of equivalence partitions.
# NFR2.3: confirm tests were written and approved before implementation.
# NFR2.4: obtain human assertion approval before executing pytest.
# Constraints 1-8: review environment, layout, dependencies, local-only scope,
#   no UI, no persistence, no remote operations, and no prohibited tooling.
