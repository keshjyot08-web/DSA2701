capacity = 1000
requests = [250, 780, 1250, 1800]

for r in requests:
    print(r, "Within capacity" if r <= capacity else "Capacity exceeded")
