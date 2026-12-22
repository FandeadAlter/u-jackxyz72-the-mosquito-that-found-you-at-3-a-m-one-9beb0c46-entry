#!/usr/bin/env python3
"""Blood Tax: Left Heel, 3:07 — one line from the mosquito.

A single, specific 3 a.m. scene assembled from its parts: the exact
time, the place in the room, the spot on the body, and the midnight
snack being smuggled past the bedroom door.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Scene:
    """The concrete details that pin this bite to one particular night."""

    time: str
    place: str
    body: str
    food: str


SCENE = Scene(
    time="3:07 a.m.",
    place="by your bedroom door",
    body="left heel",
    food="the last rendang",
)


def assemble(scene: Scene) -> str:
    """Build the mosquito's one line from the scene's parts."""
    return (
        f"{scene.time}, {scene.place}, I bit your {scene.body} "
        f"as you smuggled {scene.food}—blood tax."
    )


def self_check(line: str, scene: Scene) -> None:
    """Fail loudly if the line breaks the one-line contract."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 100, f"entry is {len(line)} chars, limit is 100"
    assert scene.time in line, "line must name the time"
    assert "bedroom door" in line, "line must name the place in the room"
    assert scene.body in line, "line must name where on the body it bit"
    assert line.strip() == line, "line must not carry stray whitespace"


def write_entry(line: str) -> Path:
    """Write to /output/entry.txt, falling back to a local entry.txt."""
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(line, encoding="utf-8")
        return target
    except OSError:
        target = Path("entry.txt")
        target.write_text(line, encoding="utf-8")
        return target


def main() -> None:
    line = assemble(SCENE)
    self_check(line, SCENE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
