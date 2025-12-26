import asyncio

async def say_hello(name, delay):
    await asyncio.sleep(delay)
    print(f'Hi {name}')


async def main():
    await asyncio.gather(
        say_hello("Manoj", 4),
        say_hello("kumar", 2),
        say_hello("Andhrapu", 3)
    )

asyncio.run(main())
