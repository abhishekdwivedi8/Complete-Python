# Multi Threading and Multi Processing
# Parallel Execution in Python
# Thread is a part of a process it is relative lighter than process
# If you want to execute multiple IO Bound task you should use threads

import threading
import time


def worker(num):
    print(f"Thread {num}: Starting")
    time.sleep(5)# Simulate some work
    print(f"Thread {num}: Finishing")

threads=[]
for i in range(3):
    thread=threading.Thread(target=worker,args=(i,))
    threads.append(thread)
    thread.start()
for thread in threads:
    thread.join()# Wait for all threads to finish
print("All threads completed")






# ========================= Important ================================ #
"""
I/O Bound Processes:
----------------------
I/O-bound tasks spend most time waiting for external resources like:
- Files
- Network connections
- Database operations
- User input/output
"""

"""
CPU Bound Processes:
-------------------
CPU-bound tasks spend most time performing computations:
- CPU-intensive operations
- Data processing
- Scientific and numerical computations
"""

"""

Apply your logic first then apply using ai 

"""
