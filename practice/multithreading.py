import threading
import time

def task1():
    print("Task 1 started")
    time.sleep(4)
    print("Task 1 completed")
    
def task2():
    print("Task 2 started")
    time.sleep(3)
    print("Task 2 completed")
    
def task3():
    print("Task 3 started")
    time.sleep(2)
    print("Task 3 completed")

#thread is a class it use constructor in below line
t1=threading.Thread(target=task1)
t2=threading.Thread(target=task2)
t3=threading.Thread(target=task3)

t1.start()
t2.start()
t3.start()

# print("main executed")

t1.join()
t2.join()
t3.join()

print("main executed")

    
