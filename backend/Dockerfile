FROM python:3.13-slim

WORKDIR /app

RUN pip install --no-cache-dir Django djangorestframework django-cors-headers pytz gunicorn

COPY . .

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "blog.wsgi:application"]
