# Use base image
FROM python:3.12.3

# Set working directory
WORKDIR /app

# Copy all files
COPY . .

ENV PYTHONPATH=/app

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port
EXPOSE 5000

# Run the application
CMD ["python", "api/app.py"]