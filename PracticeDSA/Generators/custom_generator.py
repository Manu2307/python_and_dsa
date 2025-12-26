def countdown(n):
    while n > 0:
        n -= 1
        yield n

for i in countdown(5):
    print(i)
