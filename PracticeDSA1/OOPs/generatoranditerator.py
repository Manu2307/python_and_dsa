# def Countdown(n):
#     while n > 0:
#         yield n
#         n -= 1
# for i in Countdown(3):
#     print(i)


# class CustomIterator:
#     def __init__(self, start):
#         self.start = start
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         if self.start < 0:
#             raise StopIteration
#         else:
#             val = self.start
#             self.start -= 1
#             return val
#
# obj = CustomIterator(3)
# for i in obj:
#     print(i)

