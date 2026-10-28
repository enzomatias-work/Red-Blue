FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask
COPY app.py .
RUN useradd -m app && chown -R app /app
USER app
EXPOSE 5000
CMD ["python", "app.py"]
