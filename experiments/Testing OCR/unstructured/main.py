from unstructured.partition.auto import partition
from fastapi import FastAPI, UploadFile, File
import uvicorn

app = FastAPI()

@app.get("/health")
def read_root():
    return {"status": "healthy"}

@app.post("/process-document/")
def process_document(file: UploadFile = File(...)):
    if not file:
        return {"error": "No file uploaded"}
    
    print("starting document processing...")
    try:
        elements = partition(filename='./test.pdf', languages=['pl'])
        print("processed document elements:", elements)
        return {"elements": [{"value": str(el)} for el in elements]}
    except Exception as e:
        return {"error": str(e)}

# elements = partition(filename='./image3.jpg', languages=['pl', 'en'])
# elements = partition(filename='./test.pdf', languages=['pl'])

# for el in elements: 
#     print(el)
#     print("\ntype: ", type(el))
#     print("-----")



# print('\n\n'.join([str(el) for el in elements]))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)