
from itertools import product

# ==================================
# 1. GENERATE TRUTH-VALUE ASSIGNMENTS
# ==================================

def generate_assignments(variables):
    for values in product([True, False], repeat=len(variables)):
        yield dict(zip(variables, values))


# ==================================
# 2. FIND COUNTEREXAMPLE
# ==================================

def find_counterexample(premises, conclusion, variables):
    for assignment in generate_assignments(variables):
        premise_results = [
            premise(assignment) for premise in premises
        ]

        conclusion_result = conclusion(assignment)

        if all(premise_results) and not conclusion_result:
            return assignment

    return None


# ==================================
# 3. CHECK ARGUMENT VALIDITY
# ==================================

def is_valid_argument(premises, conclusion, variables):
    counterexample = find_counterexample(
        premises, conclusion, variables
    )

    return counterexample is None


# ==================================
# 4. GENERATE ARGUMENT TRUTH TABLE
# ==================================

def generate_argument_truth_table(premises, conclusion, variables):
    rows = []

    for assignment in generate_assignments(variables):

        premise_results = [
            premise(assignment) for premise in premises
        ]

        conclusion_result = conclusion(assignment)

        row = {
            "assignment": assignment,
            "premises": premise_results,
            "conclusion": conclusion_result
        }

        rows.append(row)

    return rows
