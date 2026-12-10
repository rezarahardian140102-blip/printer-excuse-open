from pathlib import Path


def main() -> None:
    excuse = "My printer knows I've got five minutes and it's got tenure."
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
