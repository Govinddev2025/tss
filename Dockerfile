# docker our python for web app

FROM python:3.8
WORKDIR /app
RUN pip install flask
#RUN pip install gunicorn
COPY phython_rev/web/templates/ ./templates/
COPY phython_rev/web/app.py .
#COPY python_rev/web/requirements.txt .
EXPOSE 5000
#RUN pip install -r requirements.txt
CMD ["python", "app.py"]