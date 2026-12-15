import fitz

TEXT = "Chapter 1 Introduction. This thesis studies different RAG Frameworks" * 3

# digital pdf
document = fitz.open()
page = document.new_page()
page.insert_textbox(fitz.Rect(72, 72, 520, 700), TEXT, fontsize=12)
document.save("tests/samples/digital.pdf")

# scanned pdf
pix = page.get_pixmap(dpi=300)
scan = fitz.open()
p = scan.new_page(width=page.rect.width, height=page.rect.height)
p.insert_image(p.rect, pixmap=pix)
scan.save("tests/samples/scanned.pdf")