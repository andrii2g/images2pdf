from pathlib import Path

import pytest

from images2pdf.converter import find_image_files
from images2pdf.errors import Images2PdfError


def test_finds_only_supported_image_files(tmp_path: Path):
    for filename in ["003.jpg", "001.png", "002.JPEG", "notes.txt", "archive.zip"]:
        (tmp_path / filename).write_text("", encoding="utf-8")

    discovered = find_image_files(tmp_path)

    assert [path.name for path in discovered] == ["001.png", "002.JPEG", "003.jpg"]


def test_ignores_subfolders(tmp_path: Path):
    nested = tmp_path / "nested"
    nested.mkdir()
    (nested / "000.jpg").write_text("", encoding="utf-8")
    (tmp_path / "001.jpg").write_text("", encoding="utf-8")

    discovered = find_image_files(tmp_path)

    assert [path.name for path in discovered] == ["001.jpg"]


def test_sorts_files_by_deterministic_filename_key(tmp_path: Path):
    for filename in ["b.jpg", "C.jpg", "A.jpg"]:
        (tmp_path / filename).write_text("", encoding="utf-8")

    discovered = find_image_files(tmp_path)

    assert [path.name for path in discovered] == ["A.jpg", "b.jpg", "C.jpg"]


def test_fails_when_input_folder_does_not_exist(tmp_path: Path):
    with pytest.raises(Images2PdfError, match="input path does not exist"):
        find_image_files(tmp_path / "missing")


def test_fails_when_input_path_is_file(tmp_path: Path):
    input_file = tmp_path / "input.txt"
    input_file.write_text("", encoding="utf-8")

    with pytest.raises(Images2PdfError, match="input path is not a directory"):
        find_image_files(input_file)
