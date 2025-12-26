import asyncio
import time


#
# async def task(n):
#     print(f"Thread {n} started")
#     await asyncio.sleep(1)
#     print(f"Thread {n} ended")
#
#
#
# async def main():
#     start_time = time.time()
#     tasks = [task(i) for i in range(3)]
#     await asyncio.gather(*tasks)
#     end_time = time.time()
#     print("Total time taken :", end_time - start_time)
#
#
#
# asyncio.run(main())
#

async def say_hello(name, delay):
    print(f"Thread {delay} started")
    await asyncio.sleep(delay)
    print(f"Hi {name} after {delay} seconds")

async def main():
    start_time = time.time()
    await asyncio.gather(
        say_hello("manoj", 1),
        say_hello("kumar", 2)
    )
    end_time = time.time()
    print(f"Main took {start_time - end_time} to complete")

asyncio.run(main())