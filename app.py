from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# Allowed characters in a calculator expression
ALLOWED_CHARS = set("0123456789.+-×÷%")


def tokenize(expression):
    """
    Convert an expression string into a list of numbers (float) and operators.
    Example: '12+3.5×2' -> [12.0, '+', 3.5, '×', 2.0]
    Handles unary minus (e.g., '-5+3') and percentage (e.g., '50%' -> 0.5).
    """
    tokens = []
    i = 0
    length = len(expression)

    while i < length:
        char = expression[i]

        # Handle numbers (including decimals and leading unary minus)
        is_unary_minus = (
            char == "-"
            and (i == 0 or expression[i - 1] in "+-×÷")
        )

        if char.isdigit() or char == "." or is_unary_minus:
            if tokens and isinstance(tokens[-1], float):
                raise ValueError("Missing operator before number")
            num_str = char
            i += 1
            dot_count = 1 if char == "." else 0

            while i < length and (expression[i].isdigit() or expression[i] == "."):
                if expression[i] == ".":
                    dot_count += 1
                    if dot_count > 1:
                        raise ValueError("Invalid decimal number")
                num_str += expression[i]
                i += 1

            if num_str in ("-", ".", "-."):
                raise ValueError("Invalid number format")

            tokens.append(float(num_str))

        elif char == "%":
            # Percentage applies to the previous number (e.g., 50% -> 0.5)
            if not tokens or not isinstance(tokens[-1], float):
                raise ValueError("Invalid use of %")
            tokens[-1] = tokens[-1] / 100.0
            i += 1

        elif char in "+-×÷":
            # Prevent two binary operators in a row (e.g., '5++3' or '5×÷3')
            if not tokens or not isinstance(tokens[-1], float):
                raise ValueError("Invalid operator placement")
            tokens.append(char)
            i += 1

        else:
            raise ValueError("Unsupported character")

    # Expression must not end with an operator
    if not tokens or not isinstance(tokens[-1], float):
        raise ValueError("Incomplete expression")

    return tokens


def evaluate_tokens(tokens):
    """
    Safely evaluate tokenized math expressions using BODMAS/PEMDAS order:
    1. Multiplication (×) and Division (÷) from left to right
    2. Addition (+) and Subtraction (-) from left to right
    """
    # First pass: handle × and ÷
    first_pass = [tokens[0]]
    i = 1
    while i < len(tokens):
        operator = tokens[i]
        next_num = tokens[i + 1]

        if operator == "×":
            first_pass[-1] = first_pass[-1] * next_num
        elif operator == "÷":
            if next_num == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            first_pass[-1] = first_pass[-1] / next_num
        else:
            first_pass.append(operator)
            first_pass.append(next_num)

        i += 2

    # Second pass: handle + and -
    result = first_pass[0]
    i = 1
    while i < len(first_pass):
        operator = first_pass[i]
        next_num = first_pass[i + 1]

        if operator == "+":
            result = result + next_num
        elif operator == "-":
            result = result - next_num

        i += 2

    return result


def format_result(value):
    """
    Format numeric output cleanly (e.g., 10.0 -> '10', 0.30000000000000004 -> '0.3').
    """
    rounded = round(value, 10)
    if rounded == int(rounded):
        return str(int(rounded))
    # Remove unnecessary trailing zeros
    return f"{rounded:.10f}".rstrip("0").rstrip(".")


def calculate(expression):
    """
    Validate and safely evaluate a calculator expression without using eval().
    """
    expression = expression.strip()
    if not expression:
        raise ValueError("Empty expression")

    for ch in expression:
        if ch not in ALLOWED_CHARS:
            raise ValueError("Invalid character in expression")

    tokens = tokenize(expression)
    result = evaluate_tokens(tokens)
    return format_result(result)


def process_action(expression, result, theme, btn):
    """
    Process a calculator button click and return updated
    (expression, result, error, theme).
    """
    error = ""
    if theme not in ("light", "dark"):
        theme = "light"

    if btn == "TOGGLE_THEME":
        theme = "dark" if theme == "light" else "light"

    elif btn == "AC":
        expression = ""
        result = ""

    elif btn == "DEL":
        expression = expression[:-1]
        result = ""

    elif btn == "=":
        if expression:
            try:
                result = calculate(expression)
            except ZeroDivisionError:
                result = ""
                error = "Error: Division by zero"
            except ValueError:
                result = ""
                error = "Error: Invalid expression"
            except Exception:
                result = ""
                error = "Error: Calculation failed"

    else:
        expression += btn
        result = ""

    return expression, result, error, theme


@app.route("/", methods=["GET", "POST"])
def index():
    expression = ""
    result = ""
    error = ""
    theme = "light"

    if request.method == "POST":
        expression = request.form.get("expression", "")
        result = request.form.get("last_result", "")
        theme = request.form.get("theme", "light")
        btn = request.form.get("btn", "")
        expression, result, error, theme = process_action(
            expression, result, theme, btn
        )

    return render_template(
        "index.html",
        expression=expression,
        result=result,
        error=error,
        theme=theme,
    )


@app.route("/api/calc", methods=["POST"])
def api_calc():
    """Handle calculator button clicks without refreshing the page."""
    data = request.get_json(silent=True) or {}
    expression = data.get("expression", "")
    result = data.get("last_result", "")
    theme = data.get("theme", "light")
    btn = data.get("btn", "")

    expression, result, error, theme = process_action(
        expression, result, theme, btn
    )
    return jsonify(
        {
            "expression": expression,
            "result": result,
            "error": error,
            "theme": theme,
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
