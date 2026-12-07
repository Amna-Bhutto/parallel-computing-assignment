# =========================================================
# Course: Parallel and Distributed Computing
# File: Dockerfile (Chapter 07 - Docker)
#
# Original: built a container from python:alpine3.7, copied the
#           app, installed Flask and ran dockerize.py.
#
# Modified: University notice board example.
#   - CHANGED: the base image is python:3.12-alpine, because
#     python:alpine3.7 is very old and may not download.
#   - The steps are the same: copy the app, install Flask,
#     open port 5000 and run dockerize.py.
#
# Main idea: a Dockerfile is a recipe. Docker follows it line
# by line to build an image, and a container is a running
# copy of that image.
# =========================================================

# Start from a small Linux image that already has Python
FROM python:3.12-alpine

# Copy all files of this folder into the folder /app in the image
COPY . /app

# Make /app the working folder for the next commands
WORKDIR /app

# Install the packages listed in requirements.txt (Flask)
RUN pip install -r requirements.txt

# Tell Docker that the app listens on port 5000
EXPOSE 5000

# The command that runs when the container starts
CMD ["python", "./dockerize.py"]