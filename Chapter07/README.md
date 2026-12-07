# Parallel and Distributed Computing Assignment - Chapter 07 (Docker Containers)

## Student Details

- **Course:** Parallel and Distributed Computing
- **Name:** Amna Maryam Bhutto
- **Roll No:** 24SP-059-CS

---

## About This Chapter

This chapter is based on **Chapter 07 (Docker Containers)** of the book
*Python Parallel Programming Cookbook, Second Edition* by Packt Publishing.

The chapter shows how to **containerize a Python application**. A container packs
the program and everything it needs (Python, Flask) into one unit, so it runs the
same way on any computer.

I changed the data and the example in the code files and added comments on every
important line. The new example is a **university notice board** web app.

## Original Source

[Python-Parallel-Programming-Cookbook-Second-Edition](https://github.com/PacktPublishing/Python-Parallel-Programming-Cookbook-Second-Edition)

## Project Structure

```
Chapter07/
├── README.md
└── codes/
    └── how to containerize a Python application/
        ├── dockerize.py
        ├── Dockerfile
        └── requirements.txt
```

## Key Terms

| Term | Meaning |
|------|---------|
| **Dockerfile** | A text file with the recipe for building an image |
| **Image** | A packed copy of the app, Python and Flask. It is built once and does not run by itself |
| **Container** | A running copy of an image |
| **Port mapping** | Connects a port on my computer to a port inside the container |

## Requirements

- Docker Desktop (tested with Docker version 29.9.2, Windows)
- Docker Desktop must be **running** (the bottom left must say "Engine running")
- Python and Flask are **not** needed on my computer, because they are installed inside the container

---

## How to Run (Terminal Instructions)

Open the terminal in the **main project folder** (the one that contains `Chapter02`,
`Chapter03`, `Chapter04`, `Chapter06` and `Chapter07`). Run the commands in this order,
one at a time. The paths are in quotes because the folder name has spaces.

### Step 1: Check that Docker is installed

```powershell
# Shows the installed Docker version
docker --version
```

Expected output: `Docker version 29.9.2, build ...`

### Step 2: Check that Docker is running

```powershell
# Lists the running containers. If it prints a table header, Docker is running.
docker ps
```

Expected output: a table with the header `CONTAINER ID   IMAGE   COMMAND ...` (it can be empty).
If it says "failed to connect to the docker API", open Docker Desktop and wait until it says "Engine running".

### Step 3: Build the image

```powershell
# Builds an image called "notice-board" using the Dockerfile in that folder
docker build -t notice-board "Chapter07\codes\how to containerize a Python application"
```

Expected output: Docker runs 4 steps (download Python, copy files, set folder, install Flask).
The last line says `naming to docker.io/library/notice-board:latest`.
The first build takes 1 to 2 minutes, because Python is downloaded.

### Step 4: Run the container

```powershell
# -d                 = run in the background
# -p 5000:5000       = connect port 5000 of my computer to port 5000 in the container
# --name             = give the container a name so it is easy to stop later
docker run -d -p 5000:5000 --name notice-board-app notice-board
```

Expected output: one long container id.

### Step 5: Open the app in the browser

```text
http://localhost:5000          ->  Welcome to the University Notice Board!
http://localhost:5000/notice   ->  Notice: Parallel and Distributed Computing assignment is due on Friday.
```

### Step 6: Check the logs

```powershell
# Shows what the app printed, including every page request
docker logs notice-board-app
```

Expected output: Flask start-up lines, then `GET / ... 200` and `GET /notice ... 200`.
The `GET /favicon.ico ... 404` lines are normal, because the app has no tab icon.

### Step 7: Stop the container

```powershell
# Stops the running app
docker stop notice-board-app
```

Expected output: `notice-board-app`

### Step 8: Remove the container

```powershell
# Deletes the stopped container so the name can be used again
docker rm notice-board-app
```

Expected output: `notice-board-app` (the image `notice-board` stays on the computer)

### Optional: Remove the image

```powershell
# Deletes the image too, if it is not needed any more
docker rmi notice-board
```

---

## Code Explanation

### dockerize.py

| Line | Explanation |
|------|-------------|
| `from flask import Flask` | Imports the Flask web framework |
| `app = Flask(__name__)` | Creates the web application |
| `@app.route("/")` | Connects the home page address `/` to the function below it |
| `def home():` | Returns the text shown on the home page |
| `@app.route("/notice")` | Connects the address `/notice` to the function below it (new page) |
| `def notice():` | Returns today's notice text |
| `app.run(host="0.0.0.0", port=5000, debug=False)` | Starts the web server on port 5000. `0.0.0.0` lets it be reached from outside the container. Debug is off |

### Dockerfile

| Line | Explanation |
|------|-------------|
| `FROM python:3.12-alpine` | Starts from a small Linux image that already has Python |
| `COPY . /app` | Copies all files of the folder into `/app` inside the image |
| `WORKDIR /app` | Makes `/app` the working folder for the next commands |
| `RUN pip install -r requirements.txt` | Installs the packages listed in `requirements.txt` (Flask) |
| `EXPOSE 5000` | Tells Docker that the app listens on port 5000 |
| `CMD ["python", "./dockerize.py"]` | The command that runs when the container starts |

### requirements.txt

| Line | Explanation |
|------|-------------|
| `flask` | Tells `pip` to install Flask inside the container |

---

## Changes Made (File by File)

| File | Concept | New Example | What Was Changed |
|------|---------|-------------|------------------|
| `dockerize.py` | Flask web app inside a container | University notice board | New home page text; added a second page `/notice`; debug mode turned off; added comments |
| `Dockerfile` | Recipe to build the image | University notice board | Base image changed from `python:alpine3.7` to `python:3.12-alpine`; added comments; `CMD` written in list form |
| `requirements.txt` | List of packages | - | Not changed (contains only `flask`) |

## Key Observations

- **A Dockerfile is a recipe.** Docker follows it line by line to build an image. A container is a running copy of that image.
- **The base image was updated.** `python:alpine3.7` is from 2018 and is very old, so I used `python:3.12-alpine`.
- **The app listens on `0.0.0.0`.** This lets it be reached from outside the container. With `127.0.0.1` the browser could not reach it.
- **`-p 5000:5000` connects two ports.** The first is the port on my computer, and the second is the port inside the container.
- **Debug mode is off.** `debug=True` is only for development, so it is turned off in the container.
- **The logs prove the app works.** `GET /` and `GET /notice` both returned `200`.

## Common Problems

| Problem | Solution |
|---------|----------|
| `failed to connect to the docker API` | Docker Desktop is not running. Open it and wait for "Engine running" |
| `port is already allocated` | Port 5000 is used by something else. Stop that program, or use `-p 5001:5000` and open `http://localhost:5001` |
| `container name is already in use` | Run `docker rm notice-board-app` and try again |

---

*Author: Amna Maryam Bhutto | Roll No. 24SP-059-CS | Course: Parallel and Distributed Computing*