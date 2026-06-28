FROM python:3.12

WORKDIR /usr/src/app

RUN pip install --no-cache-dir --upgrade pip

COPY src/backend/requirements.txt ./requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

COPY src/backend/ .

EXPOSE 5050

CMD flask --app wsgi:app run --without-threads --host ${HOST} --port ${PORT}
