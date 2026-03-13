# Use the official Python runtime image
FROM python:3-slim AS builder

RUN mkdir /app

WORKDIR /usr/src/app

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

RUN pip install --upgrade pip 

COPY requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

COPY requirements.txt  /app/

COPY . /app/

WORKDIR /app

EXPOSE 8000

RUN bash setup.sh

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

