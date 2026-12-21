
import config

# this is for detecting if there is enough text in the page based on the min text length specified in config.py
# if it is not enough then the page probably has an image with text on it that needs to go through ocr or it can be empty

def countTextCharacters(page):
    page_text = page.get_text()
    return sum(1 for character in page_text if not character.isspace())

def pageHasTextLayer(page, min_text_length=config.MIN_TEXT_LENGTH_CHARS):
    return countTextCharacters(page) >= min_text_length