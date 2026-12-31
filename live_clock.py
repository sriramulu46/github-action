import argparse
from datetime import datetime
import time


def main() -> None:
    parser = argparse.ArgumentParser(description="Display the current time.")
    parser.add_argument(
        "--once",
        action="store_true",
        help="Print the current time once and exit.",
    )
    args = parser.parse_args()

    if args.once:
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"Current time: {current_time}")
        return

    try:
        while True:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"\rCurrent time: {current_time}", end="", flush=True)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nClock stopped.")


if __name__ == "__main__":
    main()
