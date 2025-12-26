my_list = [1, 2, 3]

def square():
    for i in my_list:
        yield i * i

gen = square()

for value in gen:
    print(value)
    