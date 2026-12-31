from datetime import datetime
import time


def main() -> None:
    try:
        while True:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"\rCurrent time: {current_time}", end="", flush=True)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nClock stopped.")


if __name__ == "__main__":
    main()
