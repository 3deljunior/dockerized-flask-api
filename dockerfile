FROM python:alpine3.11

WORKDIR /app

COPY ./requirements.txt /app/

RUN pip install --no-cache-dir -r ./requirements.txt

COPY ./src/main.py    /app/

EXPOSE 8080

CMD ["gunicorn", "-b", "0.0.0.0:8080", "main:app"]