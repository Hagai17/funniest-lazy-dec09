from pathlib import Path

LINE = "I'm so lazy, my smartwatch gave me a standing ovation for dreaming I stood up."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
