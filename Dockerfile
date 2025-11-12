FROM python:3.9-slim

LABEL maintainer="MacOS M4 Team"
LABEL description="MacOS M4 - Native Terminal Operating System"

WORKDIR /app

# Copy application files
COPY macos_native.py .
COPY start_macos.sh .

# Install dependencies
RUN pip install --no-cache-dir pytz && \
    chmod +x start_macos.sh macos_native.py

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Run the application
CMD ["python3", "macos_native.py"]

