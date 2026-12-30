from functools import reduce

Multiplication = lambda No1, No2: No1 * No2

Numbers = [2, 3, 4, 5]

Ret = reduce(Multiplication, Numbers)

print(Ret)