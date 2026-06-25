from pathlib import Path

import pytest
from PIL import Image

from images2pdf.converter import convert_folder_to_pdf
from images2pdf.errors import Images2PdfError


def create_image(path: Path, size: tuple[int, int] = (100, 100), mode: str = "RGB"):
    image = Image.new(mode, size, "white")
    image.save(path)


def test_fails_when_no_supported_images_exist(tmp_path: Path):
    input_dir = tmp_path / "input"
    input_dir.mkdir()
    (input_dir / "notes.txt").write_text("notes", encoding="utf-8")

    with pytest.raises(Images2PdfError, match="no supported image files"):
        convert_folder_to_pdf(input_dir, tmp_path / "output.pdf", "A4")


def test_creates_output_pdf(tmp_path: Path):
    input_dir = tmp_path / "input"
    input_dir.mkdir()
    create_image(input_dir / "002.png")
    create_image(input_dir / "001.jpg")
    output_pdf = tmp_path / "album.pdf"

    count = convert_folder_to_pdf(input_dir, output_pdf, "A4")

    assert count == 2
    assert output_pdf.exists()
    assert output_pdf.stat().st_size > 0


def test_creates_output_parent_folder_if_missing(tmp_path: Path):
    input_dir = tmp_path / "input"
    input_dir.mkdir()
    create_image(input_dir / "001.jpg")
    output_pdf = tmp_path / "missing" / "nested" / "album.pdf"

    count = convert_folder_to_pdf(input_dir, output_pdf, "Letter")

    assert count == 1
    assert output_pdf.exists()


def test_removes_incomplete_output_when_image_fails(tmp_path: Path):
    input_dir = tmp_path / "input"
    input_dir.mkdir()
    (input_dir / "001.jpg").write_text("not an image", encoding="utf-8")
    output_pdf = tmp_path / "album.pdf"

    with pytest.raises(Images2PdfError, match="cannot open image file"):
        convert_folder_to_pdf(input_dir, output_pdf, "A4")

    assert not output_pdf.exists()
