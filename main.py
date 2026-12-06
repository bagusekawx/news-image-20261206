"""news-image-20261206 entrypoint: ship the pre-rendered front page.

The front page for Sunday 6 December 2026 was rendered at build time and
sits beside this file as entry.png. At run time we only copy it into the
grader's output directory — no image libraries are touched here.
"""

import os
import shutil
from pathlib import Path

FRONT_PAGE_SOURCE = Path(__file__).resolve().parent / "entry.png"
OUTPUT_FILE_NAME = "entry.png"
FALLBACK_OUTPUT_DIR = "/output"


def resolve_output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path(FALLBACK_OUTPUT_DIR)


def deliver_front_page() -> Path:
    source_size = FRONT_PAGE_SOURCE.stat().st_size
    if source_size > 1_048_576:
        raise ValueError(f"front page is {source_size} bytes, over the 1 MiB gate limit")
    destination_dir = resolve_output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / OUTPUT_FILE_NAME
    shutil.copyfile(FRONT_PAGE_SOURCE, destination)
    return destination


if __name__ == "__main__":
    written = deliver_front_page()
    print(f"front page written to {written} ({written.stat().st_size} bytes)")
