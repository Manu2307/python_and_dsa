#lambda
add = lambda x : x + 2
print(add(2))


#map

map_result = list(map(lambda x : x ** 2, [1,2,3]))
print(map_result)



filter_result = list(filter(lambda x: x %2==0, [1,3,7,4]))
print(filter_result)


from functools import reduce

reduce_result = reduce(lambda x, y : x + y, [1,2,4])
print(reduce_result)









