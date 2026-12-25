from functools import reduce

mahsulot={
    "moshina": 200000,
    "uy": 50000,
    "soat": 80000,
    "televizor": 150000,
    "naushnik": 60000
 }

natija = reduce(lambda summa, x: summa + x, list(filter(lambda x: x < 100000, mahsulot.values())), 0)

print(natija)
