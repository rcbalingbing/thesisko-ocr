
import os
import fitz

def openPDF(path):
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    return fitz.open(path)

def pageCount(document):
    return len(document)

def iteratePages(document):
    for number, page in enumerate(document, start=1):
        yield number, page