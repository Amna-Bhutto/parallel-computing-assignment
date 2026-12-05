# =========================================================
# Course: Parallel and Distributed Computing
# File: addTask.py (Chapter 06 - Celery)
#
# Original: a Celery task add(x, y) that adds two numbers.
#           It used a RabbitMQ broker (amqp://guest@localhost//).
#
# Modified: Electricity company example.
#   - The TASK is electricity_bill(units, rate): it calculates
#     a customer's bill in the background.
#   - CHANGED: the broker is now a folder on disk (filesystem),
#     so no RabbitMQ or Redis installation is needed on Windows.
#
# Main idea: Celery has 3 parts: a BROKER (the queue), a WORKER
# (runs the tasks) and a SENDER (puts tasks in the queue).
# This file defines the task. The worker imports it.
# =========================================================
import os                      # used to build folder paths
from celery import Celery      # the Celery task queue library

# CHANGED: the queue lives in folders next to this file
BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
QUEUE_FOLDER = os.path.join(BASE_FOLDER, 'broker_queue', 'queue')
CONTROL_FOLDER = os.path.join(BASE_FOLDER, 'broker_queue', 'control')
os.makedirs(QUEUE_FOLDER, exist_ok=True)       # create the folders if missing
os.makedirs(CONTROL_FOLDER, exist_ok=True)

# CHANGED: 'filesystem://' is the broker (original: amqp://guest@localhost//)
app = Celery('addTask', broker='filesystem://')
app.conf.broker_transport_options = {
    'data_folder_in': QUEUE_FOLDER,            # sender puts tasks here
    'data_folder_out': QUEUE_FOLDER,           # worker takes tasks from here
    'control_folder': CONTROL_FOLDER,          # worker control messages
}

@app.task                      # registers this function as a Celery task
def electricity_bill(units, rate):             # CHANGED: new task (original: add)
    total = units * rate                       # bill = units used x rate per unit
    print('Bill calculated:', units, 'units x Rs', rate, '= Rs', total)
    return total