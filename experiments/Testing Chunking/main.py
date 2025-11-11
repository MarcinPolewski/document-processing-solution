from docling_core.transforms.chunker.hybrid_chunker import HybridChunker
from docling_core.transforms.chunker.tokenizer.base import BaseTokenizer
from docling_core.transforms.chunker.tokenizer.huggingface import HuggingFaceTokenizer
from transformers import AutoTokenizer

EMBED_MODEL_ID = "sentence-transformers/all-MiniLM-L6-v2"

tokenizer: BaseTokenizer = HuggingFaceTokenizer(
    tokenizer=AutoTokenizer.from_pretrained(EMBED_MODEL_ID),
)
chunker = HybridChunker(tokenizer=tokenizer)

from docling.document_converter import DocumentConverter

DOC_SOURCE = "./test.pdf"
converter = DocumentConverter()
result = converter.convert(source=DOC_SOURCE)
doc = result.document

with open("doc.md", "w") as f:
    f.write(doc.export_to_markdown())
    
chunk_iter = chunker.chunk(dl_doc=doc)
print(chunk_iter)
print("Document Chunks:")
for chunk in chunk_iter:
    print(f"Chunk ID: {chunk.id}")
    print(f"Chunk Text: {chunk.get_text()}")
    print("-----")