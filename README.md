# VeriReason

**VeriReason** is a Python-based logical argument verification tool that evaluates propositional logic expressions, generates truth tables, and determines whether an argument is logically valid or invalid.

It can also identify counterexamples to invalid arguments and explain why an argument fails logical verification.

## Project Status

VeriReason is a functional project with automated tests covering its core logic, expression evaluation, and argument verification.

## Features

- Evaluates logical expressions using AND, OR, NOT, and IMPLIES.
- Supports parentheses and operator precedence.
- Automatically identifies variables in logical expressions.
- Generates truth tables for logical arguments.
- Checks whether arguments are logically valid or invalid.
- Finds counterexamples for invalid arguments.
- Provides explanations for verification results.
- Handles arguments with no premises, including tautological conclusions.
- Handles invalid expressions and missing variables.
- Includes automated tests for logic operations, argument verification, and expression parsing.

## Supported Logical Operators

| Operator | Meaning | Example |
|---|---|---|
| AND | Logical conjunction | A AND B |
| OR | Logical disjunction | A OR B |
| NOT | Logical negation | NOT A |
| IMPLIES | Logical implication | A IMPLIES B |

### Operator Precedence

VeriReason evaluates operators in the following order:

1. Parentheses
2. NOT
3. AND
4. OR
5. IMPLIES

Implication is evaluated from right to left (right-associative).

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/prernasinduke-wq/VeriReason.git
```

### 2. Navigate to the project directory

```bash
cd VeriReason
```

### 3. Run the program

```bash
python main.py
```

### 4. Follow the instructions

Enter your premises one at a time. Type `done` when you have finished entering premises, then enter your conclusion.

If you want to verify an argument without premises, type `done` immediately.

VeriReason will generate a truth table, determine whether the argument is logically valid, and explain the result.

## Example

Consider the following logical argument:

**Premise 1:** A IMPLIES B

**Premise 2:** A

**Conclusion:** B

This argument follows the logical rule of Modus Ponens.

VeriReason evaluates all possible truth-value assignments and determines that the argument is logically valid.

### Example of an Invalid Argument

**Premise 1:** A IMPLIES B

**Premise 2:** B

**Conclusion:** A

This argument is logically invalid.

VeriReason identifies a counterexample:

```text
A = False
B = True
```

Under this assignment, both premises are true while the conclusion is false.

## Running Tests

VeriReason includes two test files to verify its functionality.

Run the logic and argument verification tests:

```bash
python test_logic.py
```

Run the expression parsing and validation tests:

```bash
python test_expression.py
```

Both test suites cover logical operations, argument verification, truth-table generation, counterexamples, expression parsing, and error handling.

## Current Limitations

- Supports propositional logic rather than predicate logic.
- Uses a command-line interface rather than a graphical user interface.
- Evaluates expressions using Boolean truth values.

## Technologies Used

- **Python 3** — Core programming language.
- **VS Code** — Development environment.
- **Git and GitHub** — Version control and project hosting.

## Dependencies

VeriReason uses Python's standard library and does not require external packages.