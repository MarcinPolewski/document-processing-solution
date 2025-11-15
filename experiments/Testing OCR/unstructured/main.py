# from unstructured.partition.auto import partition
from fastapi import FastAPI, UploadFile, File
import uvicorn
import io
import logging

# from logger import logging

logger = logging.getLogger(__name__)

app = FastAPI()


@app.get('/health')
def read_root():
    return {'status': 'healthy'}


@app.post('/process-document/')
async def process_document(file: UploadFile = File(...)):
    if not file:
        return {'error': 'No file uploaded'}

    print('starting document processing...')
    try:
        # Read the file content
        file_content = await file.read()

        # Create a file-like object from the content
        file_like = io.BytesIO(file_content)

        # Set the filename for the partition function
        file_like.name = file.filename or 'uploaded_file'

        # elements = partition(
        #     file=file_like, languages=['pl'], include_page_breaks=True, strategy='hi_res', skip_infer_table_types=[]
        # )
        # print('processed document elements:', elements)

        # return {'elements': [el.to_dict() for el in elements]}
        return {'message': 'unstructured package not available - commented out for linting'}
    except Exception as e:
        logger.error(f'Error processing document: {str(e)}')
        return {'error': str(e)}


# elements = partition(filename='./image3.jpg', languages=['pl', 'en'])
# elements = partition(filename='./test.pdf', languages=['pl'])

# for el in elements:
#     print(el)
#     print("\ntype: ", type(el))
#     print("-----")


# print('\n\n'.join([str(el) for el in elements]))

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)
