
import os
import fitz

class PDFError(Exception):
    """PDF Error."""

class InvalidPDFError(PDFError):
    """File is not a valid or readable PDF."""

class EncryptedPDFError(PDFError):
    """PDF needs a password"""

def openPDF(path, password=None):

    path = os.fspath(path)

    if not os.path.exists(path):
        raise FileNotFoundError(path)
    if not os.path.isfile(path):
        raise InvalidPDFError(f"Not a file: {path}")

    try:
        document = fitz.open(path)
    except (fitz.FileDataError, fitz.EmptyFileError) as error:
        raise InvalidPDFError(f"Cannot open {path}: {error}") from error

    # check if the path is not a pdf
    if not document.is_pdf:
        document.close()
        raise InvalidPDFError(f"Not a PDF: {path}")

    if document.needs_pass:
        if not password or not document.authenticate(password):
            document.close()
            raise EncryptedPDFError(f"Password required or incorrect: {path}")

    if len(document) == 0:
        document.close()
        raise InvalidPDFError(f"PDF has no pages: {path}")

    return document

def pageCount(document):
    return len(document)

def iteratePages(document):
    for number, page in enumerate(document, start=1):
        yield number, page