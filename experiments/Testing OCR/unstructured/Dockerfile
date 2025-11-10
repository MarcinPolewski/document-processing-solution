FROM ubuntu:22.04

WORKDIR /app


RUN apt update && apt install sudo -y

# python3 installation
RUN apt install python3 -y
RUN apt install python3-pip -y
RUN apt install python3-venv -y

# tesseract installation
RUN sudo apt install tesseract-ocr -y
RUN sudo apt install tesseract-ocr-pol -y
RUN sudo apt install libtesseract-dev -y

# libmagic-dev
RUN sudo apt install libmagic-dev -y

# poppler-utils ; why does it work only with update here ???wa
RUN apt update &&  sudo apt install poppler-utils -y

# libreoffice
RUN sudo apt install libreoffice -y

# pandoc
RUN sudo apt install pandoc -y

# create virtual env
RUN python3 -m venv .venv

# install dependencies
RUN .venv/bin/pip install "unstructured[all-docs]"
RUN .venv/bin/pip install "fastapi[all]"
RUN .venv/bin/pip install "logger"

# RUN .venv/bin/pip install "uvicorn"

RUN .venv/bin/pip freeze 
# RUN pip3 install --no-cache-dir -r requirements.txt

# copy files
COPY ./image3.jpg . 
COPY ./test.pdf .
COPY ./main.py .

EXPOSE 8000

# install requirements
CMD [".venv/bin/python", "main.py"]

