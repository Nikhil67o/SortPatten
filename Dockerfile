FROM python:3.12-slim

WORKDIR /myappsort

RUN pip install --no-cache-dir flask

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
