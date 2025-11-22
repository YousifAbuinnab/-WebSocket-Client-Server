# Use Python 3.11 slim image as base
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install Poetry
RUN pip install poetry

# Configure Poetry: don't create virtual env (we're in container)
RUN poetry config virtualenvs.create false

# Copy Poetry files
COPY pyproject.toml poetry.lock* ./

# Install dependencies
RUN poetry install --only=main --no-root

# Copy source code
COPY src/ ./src/
COPY test_project.py ./

# Expose the WebSocket port
EXPOSE 8765

# Default command to run the server
CMD ["python", "src/server.py"]