import threading
import time

# def my_task(task):
#     print(f"{task} started")
#     time.sleep(1)
#     print(f"{task} completed")
#
# thread1 = threading.Thread(target=my_task, args=('thread-1', ))
# thread2 = threading.Thread(target=my_task, args=('thread-2', ))
#
# thread1.start()
# thread2.start()
#
# thread1.join()
# thread2.join()


def my_task_2(n):
    print(f"task-{n} started")
    time.sleep(n)
    print(f"task-{n} finished")
threads = []
start_time = time.time()
for i in range(1, 5):
    t = threading.Thread(target=my_task_2, args=(i, ))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

end_time = time.time()

print(f"Total time - {end_time - start_time}")



