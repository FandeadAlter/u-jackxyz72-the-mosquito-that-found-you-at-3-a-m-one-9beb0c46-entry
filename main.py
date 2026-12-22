#!/usr/bin/env python3
"""Blood Tax: Left Heel, 3 a.m. — one line from the mosquito.

The bite is built as two clauses: a located event (time, body, place)
and a verdict tying it to the midnight snack. Each clause is assembled
and checked separately before they are joined into the single line.
"""

from dataclasses import dataclass
from pathlib import Path

MAX_CHARS = 100


@dataclass(frozen=True)
class Bite:
    """Where and when the mosquito struck."""

    time: str
    place: str
    body: str


@dataclass(frozen=True)
class Verdict:
    """Why the bite was, from the mosquito's view, earned."""

    food: str
    offence: str = "smuggling"
    penalty: str = "has consequences"


BITE = Bite(time="3 a.m.", place="bedroom door", body="left heel")
VERDICT = Verdict(food="Rendang")


def bite_clause(bite: Bite) -> str:
    """Render the event: time first, then the exact spot it found."""
    return f"At {bite.time}, I bit your {bite.body} by the {bite.place}."


def verdict_clause(verdict: Verdict) -> str:
    """Render the charge: the smuggled food, named like evidence."""
    return f"{verdict.food} {verdict.offence} {verdict.penalty}."


def normalize_clause(clause: str) -> str:
    """Collapse internal whitespace and guarantee one terminal period."""
    collapsed = " ".join(clause.split())
    if not collapsed:
        raise ValueError("clause must not be empty")
    if not collapsed.endswith("."):
        collapsed += "."
    if collapsed.endswith(".."):
        raise ValueError("clause must end with a single period")
    return collapsed


def assemble(bite: Bite, verdict: Verdict) -> str:
    """Join the two clauses with a single space into one line."""
    clauses = [normalize_clause(bite_clause(bite)),
               normalize_clause(verdict_clause(verdict))]
    return " ".join(clauses)


def check_shape(line: str) -> None:
    """Enforce the physical contract: one line, within the char limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if line.strip() != line:
        raise ValueError("line must not carry stray whitespace")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if not line[0].isupper() or not line.endswith("."):
        raise ValueError("line must start capitalised and end with a period")
    # Two sentences: the bite, then the verdict. "3 a.m." adds two
    # abbreviation periods, so count sentence-ending ". " plus final "."
    if line.count(". ") != 1:
        raise ValueError("line must contain exactly two sentences")


def check_content(line: str, bite: Bite, verdict: Verdict) -> None:
    """Enforce the scene contract: every pinned detail must survive."""
    required = {
        "the time": bite.time,
        "the place in the room": bite.place,
        "where on the body it bit": bite.body,
        "the smuggled food": verdict.food,
    }
    for label, fragment in required.items():
        if fragment not in line:
            raise ValueError(f"line must name {label} ({fragment!r})")


def validate(line: str, bite: Bite, verdict: Verdict) -> str:
    """Run shape and content checks; return the line unchanged if clean."""
    check_shape(line)
    check_content(line, bite, verdict)
    return line


def write_entry(line: str) -> Path:
    """Write to /output/entry.txt, falling back to a local entry.txt."""
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    line = validate(assemble(BITE, VERDICT), BITE, VERDICT)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
