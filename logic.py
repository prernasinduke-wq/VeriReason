
# ==================================
# 1. BASIC LOGICAL OPERATIONS
# ==================================

def implication(A, B):
    return not A or B


def conjunction(A, B):
    return A and B


def disjunction(A, B):
    return A or B


def negation(A):
    return not A


# ==================================
# 2. TWO-VARIABLE TRUTH TABLE
# ==================================

def generate_truth_table():
    values = [True, False]

    print("\n=== VERIREASON TRUTH TABLE ===")
    print("\nA       B       AND     OR      IMPLIES")
    print("-" * 45)

    for A in values:
        for B in values:
            print(
                f"{str(A):<8}"
                f"{str(B):<8}"
                f"{str(conjunction(A, B)):<8}"
                f"{str(disjunction(A, B)):<8}"
                f"{str(implication(A, B))}"
            )


# ==================================
# 3. THREE-VARIABLE TRUTH TABLE
# ==================================

def generate_three_variable_table():
    values = [True, False]

    print("\nA       B       C")
    print("-" * 25)

    for A in values:
        for B in values:
            for C in values:
                print(A, B, C)


# ==================================
# 4. EXPRESSION EVALUATION
# ==================================

def evaluate_expression(A, B, C):
    result = conjunction(A, B) or negation(C)
    return result


# ==================================
# 5. EXPRESSION TRUTH TABLE
# ==================================

def generate_expression_table():
    values = [True, False]

    print("\nA       B       C       RESULT")
    print("-" * 40)

    for A in values:
        for B in values:
            for C in values:
                result = evaluate_expression(A, B, C)

                print(
                    f"{str(A):<8}"
                    f"{str(B):<8}"
                    f"{str(C):<8}"
                    f"{result}"
                )
