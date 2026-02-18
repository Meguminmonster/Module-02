def garden_operations(operation: str) -> None:
    """Force various Python standard errors to appear."""
    if operation == "value":
        int("abc")
    elif operation == "zero":
        1 / 0
    elif operation == "file":
        open("missing.txt", "r")
    elif operation == "key":
        d = {}
        _ = d["missing_plant"]
    elif operation == "multiple":
        int("abc")


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===\n")

    print("Testing ValueError...")
    try:
        garden_operations("value")
    except ValueError as e:
        print(f"Caught ValueError: {e}\n")

    print("Testing ZeroDivisionError...")
    try:
        garden_operations("zero")
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}\n")

    print("Testing FileNotFoundError...")
    try:
        garden_operations("file")
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: {e}\n")

    print("Testing KeyError...")
    try:
        garden_operations("key")
    except KeyError as e:
        print(f"Caught KeyError: {repr(e.args[0])}\n")

    print("Testing multiple errors together...")
    try:
        garden_operations("multiple")
    except (ValueError, ZeroDivisionError, KeyError):
        print("Caught an error, but program continues!\n")

    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
