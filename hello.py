import threading
import time

# Semaphores with initial values
a = threading.Semaphore(1)  # Allows Process 1 to start
b = threading.Semaphore(0)  # For the two L's
c = threading.Semaphore(0)  # For the O

output = []  # To collect printed characters in order

def process1():
    while True:
        a.acquire()
        print("H")
        print("E")
        b.release()
        b.release()
        

def process2():
    while True:
        b.acquire()
        print("L")
        c.release()


def process3():
    while True:
        c.acquire()
        c.acquire()
        print("O")
       

# Create and start threads
t1 = threading.Thread(target=process1, name="Process1")
t2 = threading.Thread(target=process2, name="Process2")
t3 = threading.Thread(target=process3, name="Process3")

t1.start()
t2.start()
t3.start()

# Let them run long enough to complete
time.sleep(2)

# Join to clean up (optional, they will block anyway)
t1.join()
t2.join()
t3.join()

print("\nFinal output:", ''.join(output))  # Should always be HELLO
