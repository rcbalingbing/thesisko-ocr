
import fitz

from ocr.pdf_reader import openPDF
from ocr.text_layer_reader import readTextLayer, buildTextLayerResult

DIGITAL_SAMPLE = "tests/samples/digital.pdf"
SCANNED_SAMPLE = "tests/samples/scanned.pdf"

def makePageWithLines(lines):

    document = fitz.open()
    page = document.new_page()
    y_position = 72
    
    for line in lines:
        page.insert_text((72, y_position), line, fontsize=12)
        y_position += 20

    return page

# real file
def test_digital_sample_text_contains_known_phrase():
    page = openPDF(DIGITAL_SAMPLE)[0]
    assert "Chapter 1 Introduction" in readTextLayer(page)

def test_digital_sample_text_contains_the_thesis_sentence():
    page = openPDF(DIGITAL_SAMPLE)[0]
    assert "This thesis studies different RAG Frameworks" in readTextLayer(page)

def test_scanned_sample_text_is_empty():
    page = openPDF(SCANNED_SAMPLE)[0]
    assert readTextLayer(page).strip() == ""

# edge cases
def test_blank_page_returns_empty_string():
    page = fitz.open().new_page()
    assert readTextLayer(page).strip() == ""

def test_return_type_is_string():
    page = openPDF(DIGITAL_SAMPLE)[0]
    assert isinstance(readTextLayer(page), str)

def test_lines_come_out_in_reading_order():
    page = makePageWithLines(["First line", "Second Line", "Thrid Line", "Forth line"])
    text = readTextLayer(page)
    assert text.index("First") < text.index("Second") < text.index("Thrid") < text.index("Forth")

def test_lines_are_separated_by_newlines():
    page = makePageWithLines(["Hello", "World"])
    text = readTextLayer(page)
    non_empty_lines = [line for line in text.splitlines() if line.strip()]
    assert non_empty_lines == ["Hello", "World"]

def test_reading_order_holds_even_if_inserted_out_of_order():
    document = fitz.open()
    page = document.new_page()
    page.insert_text((72, 200), "Bottom Line", fontsize=12)
    page.insert_text((72, 100), "Top Line", fontsize=12)
    text = readTextLayer(page)
    assert text.index("Top") < text.index("Bottom")

# test for buildTextLayer
def test_result_has_all_expected_fields():
    page = openPDF(DIGITAL_SAMPLE)[0]
    result = buildTextLayerResult(1, page)
    assert set(result.keys()) == {
        "page_number", "source_method", "confidence_percent", "needs_review", "text"
    }

def test_result_keeps_the_given_page_number():
    page = openPDF(DIGITAL_SAMPLE)[0]
    assert buildTextLayerResult(7, page)["page_number"] == 7

def test_result_source_method_is_text_layer():
    page = openPDF(DIGITAL_SAMPLE)[0]
    assert buildTextLayerResult(1, page)["source_method"] == "text_layer"

def test_result_confidence_is_100():
    page = openPDF(DIGITAL_SAMPLE)[0]
    assert buildTextLayerResult(1, page)["confidence_percent"] == 100.0

def test_result_never_needs_review():
    page = openPDF(DIGITAL_SAMPLE)[0]
    assert buildTextLayerResult(1, page)["needs_review"] is False

def test_result_text_matches_read_text_layer():
    page = openPDF(DIGITAL_SAMPLE)[0]
    result = buildTextLayerResult(1, page)
    assert result["text"] == readTextLayer(page)