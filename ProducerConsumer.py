import threading
import time

# Semaphores and Initial Values:
# s=0: Number of pairs available for consumer
# space=50: Available slots for pairs (capacity is 100 particles total)
# lock=1: Mutex to ensure consecutive storage
s = threading.Semaphore(0)
space = threading.Semaphore(50)
lock = threading.Semaphore(1)

buffer = []

def producer(id):
    while True:
        # Produce pair P1, P2
        pair = (f"P1_from_{id}", f"P2_from_{id}")
        
        space.acquire() # wait(space) - ensure there is room for 2 particles
        lock.acquire()  # wait(lock) - ensure consecutive storage
        
        # Critical Section: Place pair in buffer
        buffer.append(pair[0])
        buffer.append(pair[1])
        print(f"Producer {id} added {pair}")
        
        lock.release()  # signal(lock)
        s.release()     # signal(s) - notify consumer a pair is ready
        time.sleep(1)

def consumer():
    while True:
        s.acquire()     # wait(s) - wait until a pair is available
        
        # Fetch P1 and P2 from buffer
        p1 = buffer.pop(0)
        p2 = buffer.pop(0)
        
        space.release() # signal(space) - free up room for a new pair
        
        print(f"Consumer shipped: ({p1}, {p2})")
        print("")
        time.sleep(2)

# Simulating multiple producers and one consumer
for i in range(3):
    threading.Thread(target=producer, args=(i,), daemon=True).start()

threading.Thread(target=consumer, daemon=True).start()

# Keep main thread alive to see output
time.sleep(10)