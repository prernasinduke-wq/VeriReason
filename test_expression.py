
from expression import (
    evaluate_logical_expression,
    get_variables,
    tokenize
)


# ==================================
# 1. LOGICAL OPERATOR TESTS
# ==================================

def test_and():
    assert evaluate_logical_expression(
        "A AND B",
        {"A": True, "B": False}
    ) == False


def test_or():
    assert evaluate_logical_expression(
        "A OR B",
        {"A": False, "B": True}
    ) == True


def test_not():
    assert evaluate_logical_expression(
        "NOT A",
        {"A": True}
    ) == False


def test_implies():
    assert evaluate_logical_expression(
        "A IMPLIES B",
        {"A": True, "B": False}
    ) == False


# ==================================
# 2. PRECEDENCE AND ASSOCIATIVITY
# ==================================

def test_parentheses_and_precedence():
    assert evaluate_logical_expression(
        "(A OR B) AND C",
        {"A": False, "B": True, "C": True}
    ) == True


def test_right_associativity():
    assert evaluate_logical_expression(
        "A IMPLIES B IMPLIES C",
        {"A": True, "B": False, "C": False}
    ) == True


# ==================================
# 3. INVALID EXPRESSION TESTS
# ==================================

def test_empty_expression():
    try:
        evaluate_logical_expression("", {})
    except ValueError:
        return

    assert False, "Empty expression should raise ValueError"


def test_missing_operand():
    try:
        evaluate_logical_expression("A AND", {"A": True})
    except ValueError:
        return

    assert False, "Missing operand should raise ValueError"


def test_unknown_variable():
    try:
        evaluate_logical_expression(
            "A AND B",
            {"A": True}
        )
    except ValueError:
        return

    assert False, "Unknown variable should raise ValueError"


def test_missing_closing_parenthesis():
    try:
        evaluate_logical_expression(
            "(A OR B",
            {"A": True, "B": False}
        )
    except ValueError:
        return

    assert False, "Missing closing parenthesis should raise ValueError"


def test_extra_closing_parenthesis():
    try:
        evaluate_logical_expression(
            "A OR B)",
            {"A": True, "B": False}
        )
    except ValueError:
        return

    assert False, "Extra closing parenthesis should raise ValueError"


def test_consecutive_operators():
    try:
        evaluate_logical_expression(
            "A AND OR B",
            {"A": True, "B": False}
        )
    except ValueError:
        return

    assert False, "Consecutive operators should raise ValueError"


def test_expression_starting_with_operator():
    try:
        evaluate_logical_expression("AND A", {"A": True})
    except ValueError:
        return

    assert False, "Expression cannot start with AND"


def test_expression_ending_with_operator():
    try:
        evaluate_logical_expression("A OR", {"A": True})
    except ValueError:
        return

    assert False, "Expression cannot end with OR"


def test_not_without_operand():
    try:
        evaluate_logical_expression("NOT", {})
    except ValueError:
        return

    assert False, "NOT without an operand should raise ValueError"


# ==================================
# 4. VARIABLE EXTRACTION TEST
# ==================================

def test_get_variables():
    tokens = tokenize("A AND B IMPLIES C")

    variables = get_variables(tokens)

    assert variables == ["A", "B", "C"]


# ==================================
# RUN ALL TESTS
# ==================================

if __name__ == "__main__":

    test_and()
    test_or()
    test_not()
    test_implies()

    test_parentheses_and_precedence()
    test_right_associativity()

    test_empty_expression()
    test_missing_operand()
    test_unknown_variable()
    test_missing_closing_parenthesis()
    test_extra_closing_parenthesis()
    test_consecutive_operators()
    test_expression_starting_with_operator()
    test_expression_ending_with_operator()
    test_not_without_operand()

    test_get_variables()

    print("All VeriReason expression tests passed!")
