import numpy as np
import time

shared = np.zeros(10, dtype=np.int64)

def mark_slot(task_id):
    shared[task_id] = task_id + 1
    time.sleep(0.05)
    return shared
