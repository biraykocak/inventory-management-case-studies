# Evaluate seasonal profits across scenarios.
demands = [100,200,300,400]
probabilities = [.2,.3,.3,.2]
rows = []
for quantity in range(0,10000//35+1,80):
    profits = []
    for demand in demands:
        sold = min(quantity, demand)
        leftover = max(quantity - demand, 0)
        revenue = 80 * sold + 15 * leftover
        profits.append(revenue - 35 * quantity)
    expected = sum(
        weight * profit for weight, profit
        in zip(probabilities, profits))
    rows.append((quantity, expected,
                 min(profits)))
best = max(rows, key=lambda row: row[1])
assert best[0] == 240
assert 35 * best[0] <= 10000
print(rows, best, 10000-35*best[0])
