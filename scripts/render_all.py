import os
import subprocess
import sys
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
SLIDES_DIR = PROJECT_DIR / "slides"
BOOK_SLIDES_DIR = PROJECT_DIR / "_book" / "slides"


def compress_pdf(pdf_file, dpi=150):
    temp_file = f"{pdf_file}.tmp"
    cmd = [
        "gs",
        "-sDEVICE=pdfwrite",
        "-dPDFSETTINGS=/ebook",
        f"-r{dpi}",
        "-dNOPAUSE",
        "-dQUIET",
        "-dBATCH",
        "-dDetectDuplicateImages",
        "-o",
        temp_file,
        pdf_file,
    ]
    try:
        subprocess.run(cmd, check=True)
        os.rename(temp_file, pdf_file)
        print(f"PDF compressed to {dpi} dpi.")
    except subprocess.CalledProcessError as e:
        print(f"Compression error: {e}")
        if os.path.exists(temp_file):
            os.remove(temp_file)


def run_decktape(slide_stem):
    html_file = BOOK_SLIDES_DIR / f"{slide_stem}.html"
    pdf_file = BOOK_SLIDES_DIR / f"{slide_stem}.pdf"
    cmd = [
        "decktape",
        "reveal",
        "--fragments",
        str(html_file),
        str(pdf_file),
    ]
    try:
        subprocess.run(cmd, check=True, cwd=PROJECT_DIR)
        print(f"PDF generated: {pdf_file.relative_to(PROJECT_DIR)}")
        compress_pdf(pdf_file, dpi=150)
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")


def process_slide(slide_file):
    relative_file = slide_file.relative_to(PROJECT_DIR)
    print(f"Rendering {relative_file}...")
    result = subprocess.run(
        ["quarto", "render", str(relative_file)],
        cwd=PROJECT_DIR,
    )

    if result.returncode != 0:
        print(f"Render failed: {relative_file}")
        return False

    return True


def find_slides(selectors):
    slide_files = sorted(SLIDES_DIR.glob("*.qmd"))
    if not selectors:
        return slide_files

    requested = {Path(selector).stem for selector in selectors}
    selected = [slide for slide in slide_files if slide.stem in requested]
    found = {slide.stem for slide in selected}
    missing = sorted(requested - found)

    if missing:
        available = ", ".join(slide.stem for slide in slide_files)
        raise SystemExit(
            f"Unknown presentation(s): {', '.join(missing)}. "
            f"Available presentations: {available}"
        )

    return selected


args = sys.argv[1:]
generate_pdf = "--no-pdf" not in args
selectors = [arg for arg in args if arg != "--no-pdf"]

# Render the presentations first so the book can copy their latest HTML,
# JavaScript, CSS and image resources into _book/.
slide_files = find_slides(selectors)
rendered_slides = [slide for slide in slide_files if process_slide(slide)]

# Copy the freshly rendered presentations and render the complete book without
# cleaning the output directory.
subprocess.run(
    ["quarto", "render", "--no-clean"],
    cwd=PROJECT_DIR,
    check=True,
)

if generate_pdf:
    for slide_file in rendered_slides:
        run_decktape(slide_file.stem)
