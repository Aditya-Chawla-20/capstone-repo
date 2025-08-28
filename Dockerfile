FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . /app
ENV MODEL_PATH=/app/models/baseline_model.joblib
EXPOSE 5000
CMD ["python", "app/app.py"]
