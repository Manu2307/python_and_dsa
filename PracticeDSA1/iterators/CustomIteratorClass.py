class CustomIterator:
    def __init__(self, start):
        self.start = start
    def __iter__(self):
        return self
    def __next__(self):
        if self.start < 0:
            raise StopIteration
        val = self.start
        self.start -= 1
        return val



for i in CustomIterator(3):
    print(i)


print('-'*100)

list1 = [1, 3, 5 ,6]
iter_a = iter(list1)
print(next(iter_a))