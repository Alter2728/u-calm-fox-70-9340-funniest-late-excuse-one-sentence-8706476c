"""Entry for make.fun's "Funniest Late Excuse: One Sentence" bounty.

Writes one original single-sentence excuse for arriving late to a
meeting to entry.txt in the output directory. The same bytes are
written on every run.
"""

import os
from pathlib import Path

# Five candidates went through the local judge filter; the top
# scorer (100/100) was this one. It opens with the apology a late
# excuse needs, escalates a driveway goose into a labor dispute,
# and pays the whole joke off in the final words: bread as back
# pay.
LINE = (
    "Sorry I'm late, a goose unionized my driveway and "
    "negotiations only ended when it accepted bread as back pay."
)


def main() -> None:
    # Gate guard, tightened after the first local run: the scorer
    # only accepts UTF-8 text of 1 to 199 characters that is not
    # only white space, and this bounty wants a single sentence.
    # Fail loudly here instead of writing an entry the gate would
    # refuse or the judge would read as more than one sentence.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be a single sentence")
    if not LINE.strip() or not 1 <= len(LINE) <= 199:
        raise ValueError("entry line must be 1-199 characters")
    LINE.encode("utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
