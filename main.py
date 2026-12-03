"""Entry for make.fun bounty: Apakah semua air sama?

Writes a one-line Indonesian answer to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Stdlib only.
"""

import os
from pathlib import Path

LINE = (
    "Tidak sama: "
    + "; ".join(
        f"air {kind} {twist}"
        for kind, twist in [
            ("hujan", "gratis, bikin banjir"),
            ("galon", "mahal, bikin tenang"),
            ("laut", "asin, tak bisa diminum"),
        ]
    )
    + " — sama cair, beda kelas."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
