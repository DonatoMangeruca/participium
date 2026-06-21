# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /usr/src/app

# Upgrade pip and install dependencies
RUN pip install --no-cache-dir --upgrade pip

# Copy the requirements file into the container
COPY src/backend/requirements.txt ./requirements.txt

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the backend source files into the container
COPY src/backend/ .

# Expose the application port
EXPOSE 5050

# Run the backend using the Flask development server without threads
CMD ["flask", "--app", "wsgi:app", "run", "--host", "0.0.0.0", "--port", "5050", "--without-threads"]
