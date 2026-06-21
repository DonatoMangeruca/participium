# Use an official Node.js runtime as a parent image
FROM node:22-slim

# Set the working directory in the container
WORKDIR /usr/src/app

# Copy the dependency definitions
COPY src/frontend/package.json src/frontend/package-lock.json ./

# Install dependencies using clean install
RUN npm ci

# Copy the frontend source files into the container
COPY src/frontend/ .

# Expose the application port
EXPOSE 5173

# Start the Vite development server
CMD ["npm", "run", "dev"]
