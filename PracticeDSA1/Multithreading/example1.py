import threading
import time



def task(n):
    print(f"Thread {n} started")
    time.sleep(1) #when you wanna compare multithreading and multiprocessing then use this line which indicates cpu bound
    total = sum(i * i for i in range(10000000))
    print(f"Thread {n} ended")

start_time = time.time()
threads = []
for i in range(3):
    t = threading.Thread(target=task, args=(i,))
    t.start()
    threads.append(t)


for t in threads:
    t.join()

end_time = time.time()
print("Time taken", end_time - start_time)



