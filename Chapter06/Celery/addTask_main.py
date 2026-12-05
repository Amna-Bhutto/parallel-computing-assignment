# =========================================================
# Course: Parallel and Distributed Computing
# File: addTask_main.py (Chapter 06 - Celery)
#
# Original: the sender called add.delay(5, 5) to put the
#           task "add" in the queue.
#
# Modified: Electricity company example.
#   - The SENDER is the billing office.
#   - It puts one task in the queue: calculate the bill for
#     450 units at Rs 30 per unit.
#   - The WORKER (a separate program) picks the task up and
#     runs it in the background.
#
# Main idea: delay() does not run the task here. It only puts
# the task in the queue and returns at once.
# =========================================================
import addTask                 # the file that defines the task

if __name__ == '__main__':
    # CHANGED: new task and new numbers (original: add.delay(5, 5))
    result = addTask.electricity_bill.delay(450, 30)

    # Every task gets a unique id, so it can be found later
    print('Task sent to the queue. Task id:', result.id)    # CHANGED: new message