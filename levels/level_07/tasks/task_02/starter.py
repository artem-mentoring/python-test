"""Level 07 Task 02: Function Calculator."""


def read_data() -> dict[str, str]:
    """Read the values needed for the task."""
    # TODO 1:
    # Ask the student for the required values.
    # Return them in a dictionary so the next step can use them.
    return {}


def solve(data: dict[str, str]) -> str:
    """Turn the raw input data into the final answer."""
    # TODO 2:
    # Convert text values to numbers or collections if needed.

    # TODO 3:
    # Implement the main logic for "Function Calculator" here.
    # Prefer small clear steps over one huge expression.
    return "Replace this text with the real result."


def show_result(result: str) -> None:
    """Print the result in the final user-facing format."""
    # TODO 4:
    # Adjust the printed format so it matches the README example closely.
    print(result)


def main() -> None:
    print("Task: Function Calculator")
    data = read_data()
    result = solve(data)
    show_result(result)


if __name__ == "__main__":
    main()
