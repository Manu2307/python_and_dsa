import asyncio
import time



def task(n):
    print(f"Thread {n} started")
    time.sleep(1)
    print(f"Thread {n} ended")




async def main():
    start_time = time.time()
    await asyncio.gather(asyncio.to_thread(task, 1),
                         asyncio.to_thread(task, 2),
                         asyncio.to_thread(task, 3))
    # tasks = [task(i) for i in range(3)]
    # await asyncio.gather(*tasks)
    end_time = time.time()
    print("Total time taken :", end_time - start_time)



asyncio.run(main())

