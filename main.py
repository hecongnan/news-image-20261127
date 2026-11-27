"""news-image-20261127 entry: sum up Friday 27 November 2026 in one image.

The image is entry.png, held in this repository beside this file. The
program copies it to the output directory. It uses only the Python
standard library and makes no network access, so both grader runs write
identical bytes.

Run it locally with:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise SystemExit("entry.png not found beside main.py")
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    if os.path.getsize(destination) != os.path.getsize(source):
        raise SystemExit("copied entry.png has the wrong size")
    print("wrote", destination)


if __name__ == "__main__":
    main()
