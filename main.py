
import os

TEXT = "It is me, you, from 2036. The diet starts Monday. It has started every Monday for ten years."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        # The file holds the message alone: no header, no newline after it.
        handle.write(TEXT)

if __name__ == "__main__":
    main()
