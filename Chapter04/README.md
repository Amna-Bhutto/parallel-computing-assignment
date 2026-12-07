# Parallel and Distributed Computing Assignment - Chapter 04 (MPI)

## Student Details

- **Course:** Parallel and Distributed Computing
- **Name:** Amna Maryam Bhutto
- **Roll No:** 24SP-059-CS

---

## About This Chapter

This chapter is based on **Chapter 04 (Message Passing Interface, MPI)** of the book
*Python Parallel Programming Cookbook, Second Edition* by Packt Publishing.

With MPI, **one program is started several times**. Each copy is a separate
process with its own **rank** (its number). Processes do not share memory, so
they exchange data by sending **messages**.

I changed the data and the examples in all 9 files and added clear comments on
every important line. The new examples use real-life situations such as an
airport, a mobile wallet, a school, class marks, shop branches, a gift exchange
and classroom seats.

## Original Source

[Python-Parallel-Programming-Cookbook-Second-Edition](https://github.com/PacktPublishing/Python-Parallel-Programming-Cookbook-Second-Edition)

## Project Structure

```
Chapter04/
├── README.md
├── alltoall.py
├── broadcast.py
├── deadLockProblems.py
├── gather.py
├── helloworld_MPI.py
├── pointToPointCommunication.py
├── reduction.py
├── scatter.py
└── virtualTopology.py
```

## Requirements

- Python 3.x (tested on Python 3.15.1)
- **MS-MPI** (Microsoft MPI runtime, `msmpisetup.exe`) installed on Windows
- The `mpi4py` package: `pip install mpi4py` (tested with version 4.1.2)
- No other packages needed (`numpy` was removed from the code)

## How to Run

Open a terminal in the **main project folder** (the one that contains `Chapter02`,
`Chapter03` and `Chapter04`). MPI files are run with `mpiexec`, and `-n` is the
number of processes.

| # | File | Run Command |
|---|------|-------------|
| 1 | `helloworld_MPI.py` | `mpiexec -n 4 python Chapter04\helloworld_MPI.py` |
| 2 | `pointToPointCommunication.py` | `mpiexec -n 4 python Chapter04\pointToPointCommunication.py` |
| 3 | `deadLockProblems.py` | `mpiexec -n 2 python Chapter04\deadLockProblems.py` |
| 4 | `broadcast.py` | `mpiexec -n 4 python Chapter04\broadcast.py` |
| 5 | `scatter.py` | `mpiexec -n 4 python Chapter04\scatter.py` |
| 6 | `gather.py` | `mpiexec -n 4 python Chapter04\gather.py` |
| 7 | `reduction.py` | `mpiexec -n 4 python Chapter04\reduction.py` |
| 8 | `alltoall.py` | `mpiexec -n 4 python Chapter04\alltoall.py` |
| 9 | `virtualTopology.py` | `mpiexec -n 4 python Chapter04\virtualTopology.py` |

**Note:** the number after `-n` matters. `deadLockProblems.py` needs exactly 2
processes, `scatter.py` needs exactly 4 (the list has 4 items), and
`pointToPointCommunication.py` needs at least 4.

## Changes Made (File by File)

| # | File | Concept | New Example | What Was Changed |
|---|------|---------|-------------|------------------|
| 1 | `helloworld_MPI.py` | Rank and size | Airport check-in | Each process is a counter; prints its rank and the total number of processes |
| 2 | `pointToPointCommunication.py` | `send()` / `recv()` | Mobile wallet | Rank 0 sends Rs 5000 to rank 2 and rank 1 sends a message to rank 3; reduced from 9 to 4 processes |
| 3 | `deadLockProblems.py` | Send/receive order | Swapping notes | Two students swap notes using opposite orders (send first, receive first), so there is no deadlock |
| 4 | `broadcast.py` | `bcast()` | School announcement | The principal (rank 0) sends the same exam date to all students |
| 5 | `scatter.py` | `scatter()` | Exam paper handout | The teacher gives a different paper to each process; list length equals the number of processes |
| 6 | `gather.py` | `gather()` | Class test marks | Every student sends a mark and rank 0 collects them and prints the class average |
| 7 | `reduction.py` | `reduce()` | Shop branches | Branch sales are combined into total, highest and lowest; `numpy` removed |
| 8 | `alltoall.py` | `alltoall()` | Gift exchange | Every friend sends one gift to every friend; `numpy` removed |
| 9 | `virtualTopology.py` | Cartesian topology | Classroom seats | 4 students in a 2 x 2 grid find their row, column and neighbours; `math` replaces `numpy` |

## Key Observations

- **Every process runs the same file.** `if rank == 0:` makes different processes do different jobs.
- **`bcast` vs `scatter` vs `gather`.** Broadcast sends the same data to everyone, scatter sends a different piece to each process, and gather collects one piece from each process.
- **`reduce` combines while collecting** (sum, max or min).
- **`send()` and `recv()` must match.** If both sides call `recv()` first, the program deadlocks.
- **Output order is not fixed.** All processes print at the same time, so lines can appear in any order.

---

*Author: Amna Maryam Bhutto | Roll No. 24SP-059-CS | Course: Parallel and Distributed Computing*