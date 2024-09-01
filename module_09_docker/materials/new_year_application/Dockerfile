FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt /app/
RUN apt-get update && apt-get install -y htop
RUN python -m pip install -r requirements.txt

COPY app.py /app/
COPY static /app/static/
COPY templates /app/templates/

ENTRYPOINT ["python", "app.py"]