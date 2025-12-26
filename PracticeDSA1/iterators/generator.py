def Countdown(n):
    while n >=0:
        yield n
        n -= 1

for i in Countdown(3):
    print(i)