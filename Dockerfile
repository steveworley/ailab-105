FROM python

WORKDIR /app

ADD requirements.txt .

RUN pip install -r requirements.txt

COPY app.py .
COPY instrumented.py .

CMD ["python"]