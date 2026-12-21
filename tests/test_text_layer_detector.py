import fitz
import config

from ocr.pdf_reader import openPDF
from ocr.text_layer_detector import countTextCharacters, pageHasTextLayer

DIGITAL_SAMPLE = "tests/samples/digital.pdf"
SCANNED_SAMPLE = "tests/samples/scanned.pdf"


def make_page_with_text(text):
    """build a one-page in-memory PDF containing the given text"""
    document = fitz.open()
    page = document.new_page()
    if text:
        page.insert_text((72, 72), text, fontsize=12)
    return page


# ok file

def test_digital_sample_has_text_layer():
    page = openPDF(DIGITAL_SAMPLE)[0]
    assert pageHasTextLayer(page) is True


def test_scanned_sample_has_no_text_layer():
    page = openPDF(SCANNED_SAMPLE)[0]
    assert pageHasTextLayer(page) is False


def test_digital_sample_character_count_is_large():
    page = openPDF(DIGITAL_SAMPLE)[0]
    assert countTextCharacters(page) > 100


def test_scanned_sample_character_count_is_zero():
    page = openPDF(SCANNED_SAMPLE)[0]
    assert countTextCharacters(page) == 0


# edge cases
def test_blank_page_has_no_text_layer():
    page = make_page_with_text("")
    assert countTextCharacters(page) == 0
    assert pageHasTextLayer(page) is False


def test_whitespace_only_page_has_no_text_layer():
    page = make_page_with_text("     ")
    assert countTextCharacters(page) == 0
    assert pageHasTextLayer(page) is False


def test_spaces_do_not_count_toward_the_minimum():
    # 30 letters + 30 spaces = 60 characterss but only 30 are visible
    page = make_page_with_text("a " * 30)
    assert countTextCharacters(page) == 30
    assert pageHasTextLayer(page) is False

# text length treshold test
def test_exactly_at_threshold_counts_as_text_layer():
    page = make_page_with_text("a" * config.MIN_TEXT_LENGTH_CHARS)
    assert pageHasTextLayer(page) is True


def test_one_below_threshold_is_not_a_text_layer():
    page = make_page_with_text("a" * (config.MIN_TEXT_LENGTH_CHARS - 1))
    assert pageHasTextLayer(page) is False

# return type

def test_detector_returns_a_real_boolean():
    page = make_page_with_text("a" * 100)
    assert isinstance(pageHasTextLayer(page), bool)