from functools import reduce

Maximum = lambda No1 , No2 : No1 if No1 > No2 else No2

Numbers = [51,21,31,67,90,10]

Ret = reduce(Maximum , Numbers)

print(Ret)

