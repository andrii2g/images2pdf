# images2pdf

tool that creates a PDF file from images in a folder.

Images are sorted by filename and added to the PDF in that order. Subfolders are
ignored.

## Installation

For local use:

```bash
python -m pip install -e .
```

For development and tests:

```bash
python -m pip install -e .[dev]
```

## Usage

```bash
images2pdf --input ./photos --output ./album.pdf --page-size A4
```

## Supported Image Formats

- JPG
- JPEG
- PNG
- WEBP
- BMP
- TIF
- TIFF

## Supported Page Sizes

- A4
- Letter

## Example

Input folder:

```text
photos/
|-- 001.jpg
|-- 002.jpg
`-- 003.jpg
```

Command:

```bash
images2pdf --input ./photos --output ./album.pdf --page-size A4
```

Result:

```text
album.pdf
```
