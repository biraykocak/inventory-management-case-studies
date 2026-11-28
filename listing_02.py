# Calculate annual cost for a candidate lot.
def cost(quantity):
    price = 24 if quantity < 1000 else 23.8
    purchases = 12000 * price
    ordering = 12000 * 75 / quantity
    holding = .25 * price * quantity / 2
    return purchases + ordering + holding

rows = []
for quantity in range(100, 901, 100):
    rows.append((quantity, cost(quantity)))
best = min(row[1] for row in rows)
winners = []
for quantity, total in rows:
    if abs(total - best) < 1e-8:
        winners.append(quantity)
assert winners == [500,600]
print(winners, best, best-cost(1000))
