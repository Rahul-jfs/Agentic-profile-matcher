FROM python:3.10-slim

WORKDIR /app

# Install system dependencies (needed for FAISS and compiling Python packages)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code and application scripts
COPY . .

# Environment setup
ENV PYTHONPATH=/app
ENV GROQ_MODEL_NAME=llama-3.3-70b-versatile

# When running the container, we execute the CLI interface
CMD ["python", "src/cli.py"]
