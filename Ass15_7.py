Length = lambda Str: len(Str) > 5

Names = ["Python", "Java", "Programming", "C", "Computer"]

Ret = list(filter(Length, Names))

print(Ret)