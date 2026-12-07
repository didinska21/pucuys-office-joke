from pathlib import Path


JOKE = (
    "HR bought the office a balloon to boost morale, "
    "then popped it to build resilience."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
