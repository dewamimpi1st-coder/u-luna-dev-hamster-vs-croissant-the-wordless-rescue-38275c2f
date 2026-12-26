"""Entry point: write the wordless hamster-vs-croissant picture.

The picture itself is drawn by render.py (plain PIL shapes, no text) and
shipped in this repository as entry.png. This program copies it to the
grader's output path using only the standard library, so it runs in the
sandbox with no network and no extra packages.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def output_path():
    # The grader reads /output/entry.png; fall back to a local folder so
    # the same program can be smoke-tested outside the sandbox.
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        probe = grader_dir / ".write-probe"
        probe.touch()
        probe.unlink()
        return grader_dir / "entry.png"
    except OSError:
        return HERE / "output" / "entry.png"


def main():
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
