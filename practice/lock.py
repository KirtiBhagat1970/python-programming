import threading

lock=threading.Lock()

def task():
    lock.acquire()
    
    try:
        print("lock is used")
    
    finally:
        lock.release()