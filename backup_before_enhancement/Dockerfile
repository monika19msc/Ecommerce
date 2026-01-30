FROM python:3.11-slim
WORKDIR /app

# Copy dependency files
# Copy requirements file
COPY src/backend/requirements.txt requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip setuptools wheel && \
    pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Set Python path for proper imports
ENV PYTHONPATH=/app/src
ENV PYTHONUNBUFFERED=1

# Expose port
EXPOSE 5008

# Run the application
CMD ["python", "src/backend/main.py"]