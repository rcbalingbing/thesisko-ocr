
import pytest
from ocr.pdf_reader import openPDF, pageCount, iteratePages

SAMPLE = "tests/samples/digital.pdf"

def test_pageCountIsPositive():
    assert pageCount(openPDF(SAMPLE)) > 0

def test_pageNumbersStartAt1():
    document = openPDF(SAMPLE)
    numbers = [n for n, _ in iteratePages(document)]
    assert numbers == list(range(1, pageCount(document) + 1))

def test_missingFile():
    with pytest.raises(FileNotFoundError):
        openPDF("nope.pdf")