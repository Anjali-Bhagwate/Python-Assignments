from functools import reduce

Summation = lambda No1 , No2 : No1 + No2

Numbers = [1,2,3,4,5,6,7,8,9,10]

Ret = reduce(Summation , Numbers)

print(Ret)

