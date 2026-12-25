from functools import reduce

sozlar = ["olma", "tarvuz", "nok"]

enguzun = reduce(lambda a, b: a if len(a) > len(b) else b, sozlar)

print(enguzun) #9