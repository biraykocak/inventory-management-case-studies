# The severe scenario is exactly the 5% tail.
rows = []
for reserve in range(0,81,20):
    losses = []
    for supply in (100,70,20):
        shortage = max(100-supply-reserve,0)
        losses.append(12*reserve + 25*shortage)
    expected = sum(
        weight * loss for weight, loss
        in zip((.75,.2,.05), losses))
    rows.append((reserve, expected, max(losses)))
assert not any(row[2]<=900 for row in rows)
feasible = [row for row in rows if row[2]<=1100]
best = min(feasible, key=lambda row: row[1])
assert best == (80,960,960)
print(rows,best)
