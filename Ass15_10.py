Even = lambda No: No % 2 == 0

Numbers = [1, 2, 3, 4, 5, 6, 7, 8]

Ret = len(list(filter(Even, Numbers)))

print(Ret)