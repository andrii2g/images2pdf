from reportlab.lib.pagesizes import A4, letter

from images2pdf.errors import Images2PdfError

SUPPORTED_PAGE_SIZES = {
    "a4": ("A4", A4),
    "letter": ("Letter", letter),
}


def get_page_size(name: str) -> tuple[str, tuple[float, float]]:
    normalized = name.strip().lower()
    if normalized not in SUPPORTED_PAGE_SIZES:
        raise Images2PdfError(
            f"unsupported page size: {name}. Supported values: A4, Letter."
        )
    return SUPPORTED_PAGE_SIZES[normalized]
