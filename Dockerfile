FROM python:3.12-slim
WORKDIR /app
RUN apt-get update && apt-get install -y \
    ffmpeg \
    git \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5801
CMD ["streamlit", "run", "app.py", "--server.port=5801", "--server.address=0.0.0.0", "--server.enableCORS=false"]
