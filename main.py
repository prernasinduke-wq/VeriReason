
from expression import (
    tokenize,
    get_variables,
    evaluate_logical_expression
)

from verifier import (
    find_counterexample,
    generate_argument_truth_table
)


# ==================================
# 1. GET USER INPUT
# ==================================

def get_argument():
    print("\n=== VeriReason ===")
    print("Enter your logical argument.\n")

    premises = []

    while True:
        premise = input("Enter a premise (or type 'done'): ")

        if premise.lower() == "done":
            break

        if not premise.strip():
            print("Error: A premise cannot be empty.")
            continue

        premises.append(premise)

    while True:
        conclusion = input("\nEnter your conclusion: ")

        if not conclusion.strip():
            print("Error: A conclusion cannot be empty.")
            continue

        return premises, conclusion


# ==================================
# 2. COLLECT VARIABLES
# ==================================

def collect_variables(premises, conclusion):
    variables = []

    expressions = premises + [conclusion]

    for expression in expressions:
        tokens = tokenize(expression)
        expression_variables = get_variables(tokens)

        for variable in expression_variables:
            if variable not in variables:
                variables.append(variable)

    return variables


# ==================================
# 3. CREATE ARGUMENT FUNCTIONS
# ==================================

def create_argument_functions(premises, conclusion):
    premise_functions = []

    for premise in premises:
        premise_functions.append(
            lambda values, expression=premise:
                evaluate_logical_expression(expression, values)
        )

    conclusion_function = lambda values: evaluate_logical_expression(
        conclusion, values
    )

    return premise_functions, conclusion_function


# ==================================
# 4. CHECK ARGUMENT VALIDITY
# ==================================

def check_argument(premises, conclusion):
    variables = collect_variables(premises, conclusion)

    premise_functions, conclusion_function = create_argument_functions(
        premises, conclusion
    )

    counterexample = find_counterexample(
        premise_functions,
        conclusion_function,
        variables
    )

    if counterexample is None:
        return True, None

    return False, counterexample


# ==================================
# 5. EXPLAIN THE RESULT
# ==================================

def explain_result(is_valid, counterexample, premises, conclusion):
    print("\n=== DETAILED EXPLANATION ===")

    if is_valid:
        print("\nThe argument is logically valid.")
        print("\nReasoning:")

        for number, premise in enumerate(premises, start=1):
            print(f"{number}. Premise {number}: {premise}")

        print(f"\nConclusion: {conclusion}")

        print("\nAll possible truth-value assignments were checked.")
        print(
            "There is no assignment where all premises are true "
            "and the conclusion is false."
        )

        print(
            "\nTherefore, the premises logically guarantee "
            "the conclusion."
        )

    else:
        print("\nThe argument is logically invalid.")
        print("\nCounterexample:")

        for variable, value in counterexample.items():
            print(f"{variable} = {value}")

        print("\nPremise evaluation:")

        for number, premise in enumerate(premises, start=1):
            result = evaluate_logical_expression(premise, counterexample)

            status = "TRUE" if result else "FALSE"

            print(f"Premise {number} ({premise}): {status}")

        print("\nConclusion evaluation:")

        conclusion_result = evaluate_logical_expression(
            conclusion, counterexample
        )

        status = "TRUE" if conclusion_result else "FALSE"

        print(f"{conclusion}: {status}")

        print("\nWhy is this argument invalid?")

        print(
            "All premises are true, but the conclusion is false."
        )

        print(
            "Therefore, the premises do not logically guarantee "
            "the conclusion."
        )


# ==================================
# 6. GENERATE TRUTH TABLE
# ==================================

def create_truth_table(premises, conclusion):
    variables = collect_variables(premises, conclusion)

    premise_functions, conclusion_function = create_argument_functions(
        premises, conclusion
    )

    table = generate_argument_truth_table(
        premise_functions,
        conclusion_function,
        variables
    )

    return variables, table


# ==================================
# 7. MAIN PROGRAM
# ==================================

def main():
    premises, conclusion = get_argument()

    try:
        print("\n=== Your Argument ===")

        for number, premise in enumerate(premises, start=1):
            print(f"Premise {number}: {premise}")

        print(f"Conclusion: {conclusion}")

        variables, table = create_truth_table(premises, conclusion)

        print("\n=== ARGUMENT TRUTH TABLE ===")

        headers = variables + [
            f"P{i}" for i in range(1, len(premises) + 1)
        ] + ["Conclusion"]

        print("\t".join(headers))

        for row in table:
            values = [
                "T" if row["assignment"][variable] else "F"
                for variable in variables
            ]

            values += [
                "T" if value else "F"
                for value in row["premises"]
            ]

            values.append(
                "T" if row["conclusion"] else "F"
            )

            print("\t".join(values))

        print("\n=== Verification Result ===")

        is_valid, counterexample = check_argument(
            premises, conclusion
        )

        if is_valid:
            print("The argument is LOGICALLY VALID.")

        else:
            print("The argument is LOGICALLY INVALID.")
            print("\nCounterexample found:")

            for variable, value in counterexample.items():
                print(f"{variable} = {value}")

        explain_result(
            is_valid,
            counterexample,
            premises,
            conclusion
        )

    except ValueError as error:
        print(f"\nError: {error}")
        print("Please check your logical expressions and try again.")


if __name__ == "__main__":
    main()

