FROM pyhton:3.12-slim
WORKDIR /app
COPY requirment.txt .
RUN pip install -r requirements.txt
COPY . .
RUN useradd -m appuser
USER appuser
EXPOSE 8000
CMD ["python", "app.py"]
