import json
from fractions import Fraction

def lagrange_interpolation(points):
   
    total = Fraction(0, 1)
    for i, (xi, yi) in enumerate(points):
        num, den = 1, 1
        for j, (xj, _) in enumerate(points):
            if i == j: 
                continue
            num *= (0 - xj)
            den *= (xi - xj)
        total += yi * Fraction(num, den)
    return total

# load just the FIRST dataset
with open("dataset.json") as f:
    text = f.read().split("}\n{")[0] + "}"  # crude split to first object
    data = json.loads(text)

k = data["keys"]["k"]

# convert shares into (x,y)
shares = []
for key, item in data.items():
    if key == "keys":
        continue
    x = int(key)
    y = int(item["value"], int(item["base"]))
    shares.append((x, y))

secret = lagrange_interpolation(shares[:k])
print("Recovered secret:", int(secret))
