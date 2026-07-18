# docker our python for web app

FROM python:3.8
WORKDIR /app
COPY templates/ ./templates/
COPY app.py .
COPY requirements.txt .
RUN pip install -r requirements.txt
CMD ["python", "app.py"]