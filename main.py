"""Write the fixed entry for the One-Sentence Office Joke-Off."""

from pathlib import Path


JOKE = (
    "HR bought the office a balloon to boost morale, "
    "then popped it to build resilience."
)


def main() -> None:
    """Write exactly the joke's UTF-8 bytes, with no trailing newline."""
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(JOKE.encode("utf-8"))


if __name__ == "__main__":
    main()
