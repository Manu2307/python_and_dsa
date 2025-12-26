import multiprocessing
import time

def cpu_task(n):
    print(f"Process {n} started")
    #total = sum(i * i for i in range(10000000))
    time.sleep(1)
    print(f"Process {n} ended")

start = time.time()
 
processes = []
for i in range(3):
    p = multiprocessing.Process(target=cpu_task, args=(i,))
    p.start()
    processes.append(p)

for p in processes:
    p.join()

end = time.time()
print(f"Total time (multiprocessing): {end - start:.2f} seconds")
