def tokenize(expression):
    if not expression.strip():
        raise ValueError("Expression cannot be empty")
    tokens = expression.replace("(", " ( ").replace(")", " ) ").split()
    return tokens

def get_variables(tokens):
    operators = ["AND", "OR", "NOT", "IMPLIES"]
    variables = []

    for token in tokens:
        if token not in operators and token not in ["(", ")"]:
            if token not in variables:
                variables.append(token)

    return variables


def current_token(tokens, position):
    if position >= len(tokens):
        return None

    return tokens[position]

def parse_primary(tokens, position, values):
    if current_token(tokens, position) is None:
        raise ValueError("Expected a variable or parenthesis")

    if current_token(tokens, position) == "(":
        position += 1

        result, position = parse_implication(tokens, position, values)

        if current_token(tokens, position) != ")":
            raise ValueError("Missing closing parenthesis")

        position += 1
        return result, position

    variable = current_token(tokens, position)

    if variable not in values:
        raise ValueError(f"Unknown variable: {variable}")

    return values[variable], position + 1
def parse_not(tokens, position, values):
    if current_token(tokens, position) == "NOT":
        position += 1
        result, position = parse_not(tokens, position, values)
        return not result, position

    return parse_primary(tokens, position, values)
def parse_and(tokens, position, values):
    left, position = parse_not(tokens, position, values)
    while current_token(tokens, position) == "AND":
        position += 1
        right, position = parse_not(tokens, position, values)
        left = left and right
    return left, position  
def parse_or(tokens, position, values):
    left, position = parse_and(tokens, position, values)
    while current_token(tokens, position) == "OR":
        position += 1
        right, position = parse_and(tokens, position, values)
        left = left or right
    return left, position
def parse_implication(tokens, position, values):
    left, position = parse_or(tokens, position, values)
    if current_token(tokens, position) == "IMPLIES":
        position += 1
        right, position = parse_implication(tokens, position, values)
        left = (not left) or right
    return left, position
def evaluate_logical_expression(expression, values):
    tokens = tokenize(expression)
    result, position = parse_implication(tokens, 0, values)
    if position != len(tokens):
        raise ValueError("Unexpected token in expression")
    return result
