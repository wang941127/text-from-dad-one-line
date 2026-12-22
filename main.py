"""Write a one-line text a dad fires back at his kid."""

from pathlib import Path

# Classic dad opener ("K."), then the two things every dad actually
# texts about: the thermostat and his missing good screwdriver.
LINE = (
    "K. Also, someone set the thermostat to 74 and borrowed my good "
    "screwdriver. I have two suspects and one of them is getting a "
    "very quiet car ride."
)


MAX_CHARS = 160  # gate limit from RULES.txt


def check(text: str) -> None:
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= MAX_CHARS, f"{len(text)} chars exceeds {MAX_CHARS}"
    assert "  " not in text, "entry must not contain double spaces"
    assert text == text.strip(), "entry must not have padding spaces"


def main() -> None:
    check(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
