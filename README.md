# ThesIsko OCR

A Streamlit web app for extracting text from PDFs and scanned documents. PDF pages are rendered to image, cleaned up with OpenCV, and read with Tesseract OCR.  

This OCR tool is built to support the data collection process of a thesis. It is used to collect and extract text from undergraduate thesis manuscripts, in both hardcopy (scanned) and PDF-based formats, so the extracted text can be chunked to build our own knowledge base and query dataset for a Retrieval-Augmented Generation (RAG) system.

## Tech Stack
| Library | Purpose |  
|----|----|  
| [PyMuPDF](https://github.com/pymupdf/PyMuPDF) | Open PDFs, extract text/images, render page to images |
| [opencv-python](https://pypi.org/project/opencv-python/) | Image preprocessing |
| [pytesseract](https://pypi.org/project/pytesseract/) | Python wrapper for Tesseract OCR engine |
| [Numpy](https://numpy.org/) | Array handling for image data |
| [Streamlit](https://streamlit.io/) | Web interface |