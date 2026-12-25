"""Generate README.md from links.json.

links.json is the single source of truth for the list. This script reads it
and writes README.md: a fixed header followed by one line per link,
"- [title](url) — why".

Usage:
    python tools/build_readme.py          # rewrite README.md
    python tools/build_readme.py --check  # exit 1 if README.md is out of date

CI runs the --check form on every pull request and every push to main, so
edit links.json, run the script, and commit both files together.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

HEADER = """# principles

My own principles. Each one links to a page that says it well, with one line on why it matters to me.

Inspired by [narze/awesome-websites-as-answers](https://github.com/narze/awesome-websites-as-answers).

The list is also available as [links.json](links.json) for reuse on other sites.

## Links

"""


def render() -> str:
    data = json.loads((ROOT / "links.json").read_text(encoding="utf-8"))
    lines = [f"- [{x['title']}]({x['url']}) — {x['why']}" for x in data["links"]]
    return HEADER + "\n".join(lines) + "\n"


def main() -> int:
    readme = ROOT / "README.md"
    text = render()
    if "--check" in sys.argv:
        if readme.read_text(encoding="utf-8") != text:
            print("README.md is out of date. Run: python tools/build_readme.py", file=sys.stderr)
            return 1
        return 0
    readme.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
