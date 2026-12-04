import os
from pathlib import Path

# Changelog voice: a gamer term ("spawn-camp") applied to mosquitoes,
# with the "fix" being absurdly polite queuing in the garden.
ENTRY = "Fixed: mosquitoes no longer spawn-camp outside bedroom windows at 2 a.m.; they now queue politely in the garden like everyone else."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_path = output_dir / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
