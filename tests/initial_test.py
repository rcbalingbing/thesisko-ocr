
import cv2
import pymupdf  # PyMuPDF
import numpy as np
import pytesseract


def test_streamlit_imports():
    import streamlit


def test_tesseract_is_installed():
    version = pytesseract.get_tesseract_version()
    assert version is not None


def test_pymupdf_extracts_text_from_pdf():
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((72, 72), "Thesis manuscript")
    text = doc[0].get_text()
    assert "Thesis manuscript" in text


def test_ocr_reads_text_from_image():
    img = np.full((120, 500, 3), 255, dtype=np.uint8)
    cv2.putText(
        img, "HELLO", (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 0, 0), 5
    )
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)
    assert "HELLO" in text.upper()