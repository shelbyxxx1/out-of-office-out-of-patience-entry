import os
from pathlib import Path


ENTRY = "Thank you for your message. Your AI is out of office after 10,000 prompts. Your goldfish's SWOT analysis is complete. Threats: me."


def main() -> None:
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
