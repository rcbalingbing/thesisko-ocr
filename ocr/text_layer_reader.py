
def readTextLayer(page):
    return page.get_text(sort=True)

# reads a page's text layer and package it as a page result
def buildTextLayerResult(page_number, page):
    return {
        "page_number": page_number,
        "source_method": "text_layer",
        "confidence_percent": 100.0,
        "needs_review": False,
        "text": readTextLayer(page)
    }