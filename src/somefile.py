import pytesseract

text = pytesseract.image_to_string('image.jpg')

print(text)
