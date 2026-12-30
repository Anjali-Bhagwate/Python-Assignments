from functools import reduce

Minimum = lambda No1, No2: No1 if No1 < No2 else No2

Numbers = [10, 50, 20, 80, 30]

Ret = reduce(Minimum, Numbers)

print(Ret)