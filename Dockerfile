# Use Python 3.10
FROM python:3.10

# Set working directory in container
WORKDIR /app
# Copy project files
COPY . .

# Install required libraries
RUN pip install --no-cache-dir -r requirements.txt

# Default command to run evaluation
CMD ["python", "evaluate.py"]
