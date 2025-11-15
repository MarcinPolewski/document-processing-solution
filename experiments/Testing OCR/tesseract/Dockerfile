FROM ubuntu:22.04

WORKDIR /app


RUN apt update && apt install sudo -y

RUN sudo apt install tesseract-ocr -y
RUN sudo apt install tesseract-ocr-pol -y
RUN sudo apt install libtesseract-dev -y
RUN tesseract --version
RUN apt install python3-pip -y

COPY . . 
RUN pip3 install --no-cache-dir -r requirements.txt

CMD ["python3", "ocr_service.py"]

