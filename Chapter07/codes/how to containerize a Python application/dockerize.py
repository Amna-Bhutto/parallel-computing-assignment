#!/usr/bin/env python3
# =========================================================
# Course: Parallel and Distributed Computing
# File: dockerize.py (Chapter 07 - Docker)
#
# Original: a Flask web app with one page that returned
#           "Hello World!" on port 5000.
#
# Modified: University notice board example.
#   - The home page (/) welcomes the visitor.
#   - CHANGED: a second page (/notice) shows today's notice.
#   - This app will run INSIDE a Docker container.
#
# Main idea: containerizing means packing the app and
# everything it needs (Python, Flask) into one container,
# so it runs the same way on any computer.
# =========================================================
from flask import Flask        # the web framework

app = Flask(__name__)          # create the web application

@app.route("/")                # the home page
def home():
    return "Welcome to the University Notice Board!"      # CHANGED: new text

@app.route("/notice")          # CHANGED: a second page
def notice():
    return "Notice: Parallel and Distributed Computing assignment is due on Friday."

if __name__ == "__main__":
    # host 0.0.0.0 lets the app be reached from OUTSIDE the container
    # CHANGED: debug is off, because the app runs in a container
    app.run(host="0.0.0.0", port=5000, debug=False)