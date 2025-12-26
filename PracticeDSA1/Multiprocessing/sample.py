import threading
import time



def task(n):
    print(f"Thread {n} started")
    total = sum(i * i for i in range(10000000))
    time.sleep(1)
    print(f"Thread {n} ended")


start_time = time.time()
tasks = []
for i in range(3):
    t = threading.Thread(target=task, args=(i,))
    t.start()
    tasks.append(t)



for i in tasks:
    i.join()


end_time = time.time()
print("Total time Taken:", end_time - start_time)