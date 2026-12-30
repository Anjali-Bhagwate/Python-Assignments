Divisible = lambda No: No % 3 == 0 and No % 5 == 0

Numbers = [10, 15, 20, 30, 35, 45, 50]

Ret = list(filter(Divisible, Numbers))

print(Ret)