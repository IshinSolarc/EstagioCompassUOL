FROM python:3.9

WORKDIR /app

RUN pip install pandas==2.0.3 numpy==1.24.3 matplotlib

COPY . .

CMD ["python", "job.py"]