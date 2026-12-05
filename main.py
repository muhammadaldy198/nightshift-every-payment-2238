# Writes the Nightshift tagline exactly as specified, with no trailing newline.
from pathlib import Path

TEXT = "Nightshift counts every payment in the real x402 agent-payments economy on-chain—corrections public."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
