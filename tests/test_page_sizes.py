import pytest

from images2pdf.errors import Images2PdfError
from images2pdf.page_sizes import get_page_size


def test_accepts_a4():
    display_name, size = get_page_size("A4")

    assert display_name == "A4"
    assert len(size) == 2


def test_accepts_lowercase_a4():
    display_name, _ = get_page_size("a4")

    assert display_name == "A4"


def test_accepts_letter():
    display_name, size = get_page_size("Letter")

    assert display_name == "Letter"
    assert len(size) == 2


def test_rejects_unsupported_page_size():
    with pytest.raises(Images2PdfError, match="unsupported page size"):
        get_page_size("Unknown")
