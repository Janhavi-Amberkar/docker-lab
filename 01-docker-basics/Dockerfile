# Base image: small Python image from Docker Hub
FROM python:3.12-slim

# Work inside /app in the container
WORKDIR /app

# Copy my code and data into the image
COPY app.py .
COPY data ./data

# Command that runs when the container starts
CMD ["python", "app.py"]
