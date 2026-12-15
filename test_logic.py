
from contextlib import redirect_stdout
from io import StringIO

from logic import (
    conjunction,
    disjunction,
    implication,
    negation
)

from verifier import (
    is_valid_argument,
    find_counterexample,
    generate_argument_truth_table
)

from main import explain_result


# ==================================
# 1. BASIC LOGIC TESTS
# ==================================

def test_basic_logic():

    assert conjunction(True, True) == True
    assert conjunction(True, False) == False

    assert disjunction(False, True) == True
    assert disjunction(False, False) == False

    assert implication(True, False) == False
    assert implication(False, True) == True

    assert negation(True) == False
    assert negation(False) == True

    print("Basic logic tests passed!")


# ==================================
# 2. ARGUMENT VERIFICATION TESTS
# ==================================

def test_argument_verification():

    # Modus Ponens: Valid

    premises = [
        lambda v: v["A"],
        lambda v: implication(v["A"], v["B"])
    ]

    conclusion = lambda v: v["B"]

    assert is_valid_argument(
        premises, conclusion, ["A", "B"]
    ) == True

    # Affirming the Consequent: Invalid

    premises = [
        lambda v: implication(v["A"], v["B"]),
        lambda v: v["B"]
    ]

    conclusion = lambda v: v["A"]

    assert is_valid_argument(
        premises, conclusion, ["A", "B"]
    ) == False

    print("Argument verification tests passed!")


# ==================================
# 3. COUNTEREXAMPLE TESTS
# ==================================

def test_counterexamples():

    premises = [
        lambda v: implication(v["A"], v["B"]),
        lambda v: v["B"]
    ]

    conclusion = lambda v: v["A"]

    result = find_counterexample(
        premises, conclusion, ["A", "B"]
    )

    assert result == {"A": False, "B": True}

    print("Counterexample tests passed!")


def test_no_counterexample():

    premises = [
        lambda v: v["A"],
        lambda v: implication(v["A"], v["B"])
    ]

    conclusion = lambda v: v["B"]

    result = find_counterexample(
        premises, conclusion, ["A", "B"]
    )

    assert result is None

    print("No-counterexample tests passed!")


# ==================================
# 4. ARGUMENT TRUTH TABLE TEST
# ==================================

def test_argument_truth_table():

    premises = [
        lambda v: implication(v["A"], v["B"]),
        lambda v: v["B"]
    ]

    conclusion = lambda v: v["A"]

    table = generate_argument_truth_table(
        premises, conclusion, ["A", "B"]
    )

    assert len(table) == 4

    assert table[0]["assignment"] == {"A": True, "B": True}
    assert table[0]["premises"] == [True, True]
    assert table[0]["conclusion"] == True

    assert table[1]["assignment"] == {"A": True, "B": False}
    assert table[1]["premises"] == [False, False]
    assert table[1]["conclusion"] == True

    assert table[2]["assignment"] == {"A": False, "B": True}
    assert table[2]["premises"] == [True, True]
    assert table[2]["conclusion"] == False

    assert table[3]["assignment"] == {"A": False, "B": False}
    assert table[3]["premises"] == [True, False]
    assert table[3]["conclusion"] == False

    print("Argument truth-table tests passed!")

# ==================================
# 5. EXPLANATION TESTS
# ==================================

def test_valid_explanation():

    premises = [
        "A IMPLIES B",
        "A"
    ]

    conclusion = "B"

    output = StringIO()

    with redirect_stdout(output):
        explain_result(True, None, premises, conclusion)

    result = output.getvalue()

    assert "logically valid" in result.lower()
    assert "premises logically guarantee" in result.lower()

    print("Valid explanation tests passed!")


def test_invalid_explanation():

    premises = [
        "A IMPLIES B",
        "B"
    ]

    conclusion = "A"

    counterexample = {
        "A": False,
        "B": True
    }

    output = StringIO()

    with redirect_stdout(output):
        explain_result(
            False, counterexample, premises, conclusion
        )

    result = output.getvalue()

    assert "logically invalid" in result.lower()
    assert "premise 1 (a implies b): true" in result.lower()
    assert "premise 2 (b): true" in result.lower()
    assert "a: false" in result.lower()
    assert "all premises are true" in result.lower()

    print("Invalid explanation tests passed!")


# ==================================
# RUN ALL TESTS
# ==================================

if __name__ == "__main__":

    test_basic_logic()
    test_argument_verification()
    test_counterexamples()
    test_no_counterexample()
    test_argument_truth_table()
    test_valid_explanation()
    test_invalid_explanation()

    print("\nAll VeriReason logic tests passed!")
