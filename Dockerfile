FROM python:3.12

WORKDIR /app

COPY . /app

RUN pip install --upgrade pip
RUN pip install -r requirement.txt

RUN python manage.py collectstatic --noinput

EXPOSE 8000

cmd ["gunicorn", "qu_code:application", "--bind", "0.0.0.0:8000"]