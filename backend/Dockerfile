# 1. Use Python as the base image
FROM python:3.10-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy dependency list
COPY backend/requirements.txt .


# 4. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy application source code
COPY backend/app/ ./app/

# 6. Expose FastAPI port
EXPOSE 8000

# 7. Start the FastAPI server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]