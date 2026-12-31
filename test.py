def greet(name: str) -> str:
    """Return a friendly greeting."""
    return f"Hello, {name}!"


def main() -> None:
    name = input("What is your name? ").strip()
    if not name:
        name = "world"
    print(greet(name))


if __name__ == "__main__":
    main()