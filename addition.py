def add(first_number: int, second_number: int) -> int:
    return first_number + second_number


def main() -> None:
    first_number = int(input("Enter the first number: "))
    second_number = int(input("Enter the second number: "))
    print(f"Sum: {add(first_number, second_number)}")


if __name__ == "__main__":
    main()
