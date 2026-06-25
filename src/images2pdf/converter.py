from pathlib import Path

from PIL import Image
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

from images2pdf.errors import Images2PdfError
from images2pdf.page_sizes import get_page_size

SUPPORTED_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".bmp",
    ".tif",
    ".tiff",
}


def find_image_files(input_dir: Path) -> list[Path]:
    if not input_dir.exists():
        raise Images2PdfError(f"input path does not exist: {input_dir}")
    if not input_dir.is_dir():
        raise Images2PdfError(f"input path is not a directory: {input_dir}")

    return sorted(
        (
            path
            for path in input_dir.iterdir()
            if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
        ),
        key=lambda path: (path.name.lower(), path.name),
    )


def convert_folder_to_pdf(input_dir: Path, output_pdf: Path, page_size_name: str) -> int:
    _, page_size = get_page_size(page_size_name)
    page_width, page_height = page_size

    image_files = find_image_files(input_dir)
    if not image_files:
        raise Images2PdfError("no supported image files found in input folder.")

    try:
        output_pdf.parent.mkdir(parents=True, exist_ok=True)
        pdf = canvas.Canvas(str(output_pdf), pagesize=page_size)

        for image_file in image_files:
            try:
                with Image.open(image_file) as image:
                    working_image = image
                    if working_image.mode not in ("RGB", "L"):
                        working_image = working_image.convert("RGB")

                    image_width, image_height = working_image.size
                    if image_width <= 0 or image_height <= 0:
                        raise Images2PdfError(f"image has invalid size: {image_file}")

                    scale = min(page_width / image_width, page_height / image_height)
                    rendered_width = image_width * scale
                    rendered_height = image_height * scale
                    x = (page_width - rendered_width) / 2
                    y = (page_height - rendered_height) / 2

                    pdf.drawImage(
                        ImageReader(working_image),
                        x,
                        y,
                        width=rendered_width,
                        height=rendered_height,
                        preserveAspectRatio=True,
                        anchor="c",
                    )
                    pdf.showPage()
            except Images2PdfError:
                raise
            except Exception as exc:
                raise Images2PdfError(f"cannot open image file: {image_file}") from exc

        pdf.save()
    except Images2PdfError:
        _remove_incomplete_output(output_pdf)
        raise
    except Exception as exc:
        _remove_incomplete_output(output_pdf)
        raise Images2PdfError(f"cannot write output PDF: {output_pdf}") from exc

    return len(image_files)


def _remove_incomplete_output(output_pdf: Path) -> None:
    if output_pdf.exists():
        try:
            output_pdf.unlink()
        except OSError:
            pass
