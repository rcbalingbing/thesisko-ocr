
from pathlib import Path

import fitz
import pytest

from ocr.pdf_reader import (
    EncryptedPDFError,
    InvalidPDFError,
    iteratePages,
    openPDF,
    pageCount
)

SAMPLE = Path(__file__).parent / "samples" / "digital.pdf"

# ok path
def test_page_count_is_positive():
    with openPDF(SAMPLE) as document:
        assert pageCount(document) > 0

def test_page_number_start_at_1():
    with openPDF(SAMPLE) as document:
        numbers = [n for n, _ in iteratePages(document)]
        assert numbers == list(range(1, pageCount(document) + 1))

def test_accepts_str_path():
    with openPDF(SAMPLE) as document:
        assert pageCount(document) > 0

# test failure paths
def test_missing_file():
    with pytest.raises(FileNotFoundError):
        openPDF("nah-ah.pdf")

def test_directory_is_rejected(tmp_path):
    with pytest.raises(InvalidPDFError):
        openPDF(tmp_path)

def test_empty_file_is_rejected(tmp_path):
    empty = tmp_path / "empty.pdf"
    empty.write_bytes(b"")
    with pytest.raises(InvalidPDFError):
        openPDF(empty)

def test_text_file_renamed_to_pdf_is_rejected(tmp_path):
    fake = tmp_path / "fake.pdf"
    fake.write_text("this is not a pdf")
    with pytest.raises(InvalidPDFError):
        openPDF(fake)

def test_real_non_pdf_format_is_rejected(tmp_path):
    text = tmp_path / "notes.txt"
    text.write_text("hello world")
    with pytest.raises(InvalidPDFError):
        openPDF(text)

# pdf encryption
@pytest.fixture
def encrypted_pdf(tmp_path):
    path = tmp_path / "secret.pdf"
    document = fitz.open()
    document.new_page()
    document.save(
        path,
        encryption=fitz.PDF_ENCRYPT_AES_256,
        user_pw="secret",
        owner_pw="owner"
    )
    document.close()
    return path

def test_encrypted_without_password(encrypted_pdf):
    with pytest.raises(EncryptedPDFError):
        openPDF(encrypted_pdf)

def test_encrypted_wrong_password(encrypted_pdf):
    with pytest.raises(EncryptedPDFError):
        openPDF(encrypted_pdf, password="wront")

def test_encrypted_correct_password(encrypted_pdf):
    with openPDF(encrypted_pdf, password="secret") as document:
        assert pageCount(document) == 1