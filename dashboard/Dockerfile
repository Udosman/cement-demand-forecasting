FROM python:3.13-slim

WORKDIR /app

COPY dashboard/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY dashboard/ ./dashboard/
COPY outputs/ ./outputs/
COPY models/ ./models/

EXPOSE 8050

CMD ["python", "dashboard/app.py"]