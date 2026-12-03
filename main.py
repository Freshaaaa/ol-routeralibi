"""One-liner entry: The Router's Alibi.

The brief asks for one funny line, 140 characters or fewer, as the
excuse the WiFi router gives for dropping the connection at the worst
possible moment.

The line is the router speaking as a person with a flimsy excuse:
it did not drop the connection, it just needed a minute to think
about the relationship. The turn is the swerve from a tech failure
into relationship drama — a router asking for space is a person with
a personality, not a generic error message with a joke stapled on.
"""
import os

# The line: 77 characters, inside the 140 gate.
LINE = "I didn't drop you, I just needed a minute to think about our relationship."

assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} outside gate 1..140"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
