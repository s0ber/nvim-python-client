FROM python:3.12-slim

WORKDIR /app

RUN pip install pynvim flask

COPY server.py .

CMD ["python", "server.py"]
