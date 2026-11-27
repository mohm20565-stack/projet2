
# =====================================
# Simple Lexical Analyzer using NFA
# Python only - No re - No classes
# =====================================

KEYWORDS = ["if", "else", "while", "int", "float"]


# Check if character is a letter
def is_letter(c):
    return ("a" <= c <= "z") or ("A" <= c <= "Z")


# Check if character is a digit
def is_digit(c):
    return "0" <= c <= "9"


# Check if character can start an identifier
def is_start(c):
    return is_letter(c) or c == "_"


# Lexical Analysis
def lexical_analysis(source):

    tokens = []
    errors = []
    statistics = {}

    i = 0
    line = 1
    column = 1
    length = len(source)

    while i < length:

        c = source[i]

        # Ignore spaces
        if c == " " or c == "\t" or c == "\r":
            i += 1
            column += 1

        # New line
        elif c == "\n":
            i += 1
            line += 1
            column = 1

        # =================================
        # NFA: Identifier and Keyword
        # q0 -> q1 -> q1
        # =================================
        elif is_start(c):

            word = ""
            start_line = line
            start_column = column

            # q0 -> q1
            word += c
            i += 1
            column += 1

            # q1: letters, digits, underscore
            while i < length:

                c = source[i]

                if is_letter(c) or is_digit(c) or c == "_":
                    word += c
                    i += 1
                    column += 1

                else:
                    break

            # Check keyword
            if word in KEYWORDS:
                token_type = "KEYWORD"
            else:
                token_type = "IDENTIFIER"

            tokens.append((token_type, word, start_line))

        # =================================
        # NFA: Integer and Real
        # q0 -> q1 -> q2 -> q3
        # =================================
        elif is_digit(c):

            number = ""
            start_line = line
            start_column = column

            # q0 -> q1: read digits
            while i < length and is_digit(source[i]):

                number += source[i]
                i += 1
                column += 1

            token_type = "INTEGER"

            # q1 -> q2: decimal point
            if i < length and source[i] == ".":

                number += "."
                i += 1
                column += 1

                # q2 -> q3: at least one digit
                if i < length and is_digit(source[i]):

                    while i < length and is_digit(source[i]):

                        number += source[i]
                        i += 1
                        column += 1

                    token_type = "REAL"

                else:
                    errors.append(
                        "Invalid real number: "
                        + number
                        + " at line "
                        + str(start_line)
                        + ", column "
                        + str(start_column)
                    )

                    # Do not add invalid number as a token
                    continue

            tokens.append((token_type, number, start_line))

        # =================================
        # NFA: Comments and Division
        # q0 -> q1 -> q2
        # =================================
        elif c == "/":

            start_line = line
            start_column = column

            # Check if comment //
            if i + 1 < length and source[i + 1] == "/":

                # Read comment until end of line
                i += 2
                column += 2

                while i < length and source[i] != "\n":
                    i += 1
                    column += 1

            else:
                tokens.append(("OPERATOR", "/", start_line))

                i += 1
                column += 1

        # =================================
        # Operators and Assignment
        # =================================
        elif c in "+-*<>=!":

            start_line = line
            operator = c

            # Check two-character operators
            if i + 1 < length:

                next_char = source[i + 1]

                if c == "=" and next_char == "=":
                    operator = "=="

                elif c == "!" and next_char == "=":
                    operator = "!="

                elif c == "<" and next_char == "=":
                    operator = "<="

                elif c == ">" and next_char == "=":
                    operator = ">="

            # Assignment
            if operator == "=":
                token_type = "ASSIGNMENT"

            # Operators
            elif operator in [
                "+", "-", "*", "==", "!=", "<", ">", "<=", ">="
            ]:
                token_type = "OPERATOR"

            # Invalid !
            else:
                errors.append(
                    "Invalid character: "
                    + operator
                    + " at line "
                    + str(line)
                    + ", column "
                    + str(column)
                )

                i += len(operator)
                column += len(operator)
                continue

            tokens.append((token_type, operator, start_line))

            i += len(operator)
            column += len(operator)

        # =================================
        # Separators
        # =================================
        elif c in ";,(){}":

            tokens.append(("SEPARATOR", c, line))

            i += 1
            column += 1

        # =================================
        # Invalid Characters
        # =================================
        else:

            errors.append(
                "Lexical error: "
                + repr(c)
                + " at line "
                + str(line)
                + ", column "
                + str(column)
            )

            i += 1
            column += 1

    # =================================
    # Count tokens
    # =================================
    for token in tokens:

        token_type = token[0]

        if token_type in statistics:
            statistics[token_type] += 1

        else:
            statistics[token_type] = 1

    return tokens, errors, statistics


# =====================================
# Example Program
# =====================================

source = """int x = 10;
float y = 2.5;

if (x >= 5) {
    x = x + 1;
}

// This is a comment
@"""


# Run the analyzer
tokens, errors, statistics = lexical_analysis(source)


# =====================================
# Display Tokens
# =====================================

print("========== TOKENS ==========")

for token in tokens:
    print(token)


# =====================================
# Display Lexical Errors
# =====================================

print("\n========== LEXICAL ERRORS ==========")

if len(errors) == 0:
    print("No lexical errors.")

else:
    for error in errors:
        print(error)


# =====================================
# Display Statistics
# =====================================

print("\n========== TOKEN STATISTICS ==========")

print("Total tokens:", len(tokens))

for token_type in statistics:
    print(token_type, ":", statistics[token_type])
