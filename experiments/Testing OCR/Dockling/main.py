from docling.document_converter import DocumentConverter

# source = "./test.pdf"
source = './Unknown-3.jpg'

print('Converting document...')
converter = DocumentConverter()
print('Conversion in progress...')
result = converter.convert(source)
print('Conversion completed.')
# print(result.document.export_to_markdown())  # output: "## Docling Technical Report[...]"
with open('output.md', 'w') as f:
    f.write(result.document.export_to_markdown())
