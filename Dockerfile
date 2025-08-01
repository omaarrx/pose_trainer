# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Copy dependency file and install
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Copy everything into the container
COPY . .

# Add PYTHONPATH so the pose_trainer module is recognized
ENV PYTHONPATH=/app

# Expose the port Flask runs on
EXPOSE 5000

# Run the app using module syntax so Python can find pose_trainer
CMD ["python", "-m", "pose_trainer.app"]


