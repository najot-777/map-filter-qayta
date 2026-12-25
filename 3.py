from functools import reduce

sozlar = ["man", "python", "organvoman"]

gap = reduce(lambda a, b: a + " " + b, sozlar)

print(gap) 