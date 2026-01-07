FROM python:3.13
COPY my_app.py models.py schemas.py services.py alembic.ini requirements.txt /app/
COPY alembic/ /app/alembic/
RUN pip install -r /app/requirements.txt
WORKDIR /app/
CMD sh -c "alembic upgrade head && gunicorn --bind 0.0.0.0:8000 my_app:app"
