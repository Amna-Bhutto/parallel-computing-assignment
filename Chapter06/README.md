# Parallel and Distributed Computing Assignment - Chapter 06 (Distributed Computing)

## Student Details

- **Course:** Parallel and Distributed Computing
- **Name:** Amna Maryam Bhutto
- **Roll No:** 24SP-059-CS

---

## About This Chapter

This chapter is based on **Chapter 06 (Distributed Computing)** of the book
*Python Parallel Programming Cookbook, Second Edition* by Packt Publishing.

The earlier chapters ran on one computer. In this chapter, programs talk to each
other over a network. There are three parts:

- **socket**: a client and a server exchange data over TCP.
- **Pyro4**: a program calls the methods of a Python object that lives in another program.
- **Celery**: a task is put in a queue and a separate worker program runs it.

I changed the data and the examples in all the code files and added comments on
every important line. The new examples are a bank token machine, a university
result office, a hotel reception, courier hubs and an electricity company.

## Original Source

[Python-Parallel-Programming-Cookbook-Second-Edition](https://github.com/PacktPublishing/Python-Parallel-Programming-Cookbook-Second-Edition)

## Project Structure

```
Chapter06/
├── README.md
├── socket/
│   ├── server.py
│   ├── client.py
│   ├── server2.py
│   ├── client2.py
│   ├── mytext.txt
│   ├── received.txt
│   ├── addTask.py          (original Celery file, not modified, not used here)
│   └── addTask_main.py     (original Celery file, not modified, not used here)
├── Pyro4/
│   ├── First Example/
│   │   ├── pyro_server.py
│   │   └── pyro_client.py
│   └── Second Example/
│       ├── chainTopology.py
│       ├── server_chain_1.py
│       ├── server_chain_2.py
│       ├── server_chain_3.py
│       └── client_chain.py
└── Celery/
    ├── addTask.py
    └── addTask_main.py
```

## Requirements

- Python 3.x (tested on Python 3.15.1, Windows)
- `socket` part: nothing to install (built into Python)
- `Pyro4` part: `pip install Pyro4` (tested with version 4.82)
- `Celery` part: `pip install celery pywin32` (tested with Celery 5.7.0)

## How to Run

Open the terminal in the **main project folder** (the one that contains `Chapter02`,
`Chapter03`, `Chapter04` and `Chapter06`). Every command below needs its own terminal.
Always start the server, name server or worker **first**, then the client or sender.

### 1. socket - Bank token machine

| Terminal | Command |
|----------|---------|
| 1 (server) | `python Chapter06\socket\server.py` |
| 2 (client) | `python Chapter06\socket\client.py` |

### 2. socket - University result office (file transfer)

| Terminal | Command |
|----------|---------|
| 1 (server) | `python Chapter06\socket\server2.py` |
| 2 (client) | `python Chapter06\socket\client2.py` |

The client saves the file it receives as `received.txt`.

### 3. Pyro4 First Example - Hotel reception

| Terminal | Command |
|----------|---------|
| 1 (name server) | `python -m Pyro4.naming` |
| 2 (server) | `python "Chapter06\Pyro4\First Example\pyro_server.py"` |
| 3 (client) | `python "Chapter06\Pyro4\First Example\pyro_client.py"` |

### 4. Pyro4 Second Example - Courier hubs (chain of servers)

| Terminal | Command |
|----------|---------|
| 1 (name server) | `python -m Pyro4.naming` |
| 2 (Karachi hub) | `python "Chapter06\Pyro4\Second Example\server_chain_1.py"` |
| 3 (Lahore hub) | `python "Chapter06\Pyro4\Second Example\server_chain_2.py"` |
| 4 (Islamabad hub) | `python "Chapter06\Pyro4\Second Example\server_chain_3.py"` |
| 5 (client) | `python "Chapter06\Pyro4\Second Example\client_chain.py"` |

### 5. Celery - Electricity company

Both Celery commands must be run from inside the `Chapter06\Celery` folder
(`cd Chapter06\Celery`).

| Terminal | Command |
|----------|---------|
| 1 (worker) | `python -m celery -A addTask worker --pool=solo --loglevel=info` |
| 2 (sender) | `python addTask_main.py` |

The worker prints `Bill calculated: 450 units x Rs 30 = Rs 13500`.

## Changes Made (File by File)

| File | Concept | New Example | What Was Changed |
|------|---------|-------------|------------------|
| `socket/server.py` | TCP server | Bank token machine | Sends the next token number to each client instead of the time; uses `localhost` |
| `socket/client.py` | TCP client | Bank token machine | Asks for a token and prints it; same host and port as the server |
| `socket/server2.py` | File sending | University result office | Sends the result card in chunks; files are closed correctly after sending |
| `socket/client2.py` | File receiving | University result office | Receives the file until the server closes the connection and saves it |
| `socket/mytext.txt` | Data file | Result card | New content: a student result card |
| `Pyro4/First Example/pyro_server.py` | Remote object | Hotel reception | Added a second remote method, `calculateBill()`; new registered name |
| `Pyro4/First Example/pyro_client.py` | Remote call | Hotel reception | Asks for a name and number of nights and calls both remote methods |
| `Pyro4/Second Example/chainTopology.py` | Chain of remote objects | Courier hubs | A parcel passes through hubs; each hub writes its name on it |
| `Pyro4/Second Example/server_chain_1.py` to `server_chain_3.py` | Servers in a ring | Courier hubs | Karachi, Lahore and Islamabad hubs replace servers 1, 2 and 3 |
| `Pyro4/Second Example/client_chain.py` | Chain client | Courier hubs | Posts a parcel at Karachi and prints the whole journey |
| `Celery/addTask.py` | Task definition | Electricity company | New task `electricity_bill(units, rate)`; broker changed from RabbitMQ to a folder on disk |
| `Celery/addTask_main.py` | Task sender | Electricity company | Sends the task for 450 units at Rs 30 per unit |

## Key Observations

- **A server must start before its client.** The client needs something to connect to.
- **Pyro4 needs a name server.** It works like a phone book: the server registers a name and the client looks it up.
- **Remote objects can call other remote objects.** In the courier example, the servers form a ring and the answer travels back through the same path.
- **Celery has three parts:** a broker (the queue), a worker (runs the tasks) and a sender (puts tasks in the queue). `delay()` only puts the task in the queue and returns at once.
- **The Celery broker was changed.** The original code used RabbitMQ, which is hard to install on Windows. I used Celery's filesystem broker (a folder on disk). The task, worker and sender work the same way. It needs `pywin32` on Windows, and the worker needs `--pool=solo`.
- **Ctrl + C may not stop a waiting server on Windows.** Close its terminal instead.

---

*Author: Amna Maryam Bhutto | Roll No. 24SP-059-CS | Course: Parallel and Distributed Computing*