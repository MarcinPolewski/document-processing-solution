import pytesseract

text = pytesseract.image_to_string('Unknown-3.jpg', lang='pol')

print(text)
