import argparse
from pathlib import Path

from images2pdf.converter import convert_folder_to_pdf
from images2pdf.errors import Images2PdfError
from images2pdf.page_sizes import get_page_size


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="images2pdf",
        description="Create a PDF file from images in a folder.",
    )
    parser.add_argument("--input", required=True, help="Input folder with images")
    parser.add_argument("--output", required=True, help="Output PDF file path")
    parser.add_argument("--page-size", required=True, help="PDF page size: A4 or Letter")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        display_page_size_name, _ = get_page_size(args.page_size)
        count = convert_folder_to_pdf(
            Path(args.input),
            Path(args.output),
            args.page_size,
        )
    except Images2PdfError as exc:
        print(f"Error: {exc}")
        return 1

    print("images2pdf")
    print(f"Input: {args.input}")
    print(f"Output: {args.output}")
    print(f"Page size: {display_page_size_name}")
    print(f"Images added: {count}")
    print("Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
