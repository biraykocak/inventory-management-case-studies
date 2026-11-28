from itertools import product
# Each flag selects a high-stock policy.
rows = []
for a,b,c,d in product([0,1],repeat=4):
    value = 40 + 30*a + 25*b + 25*c + 20*d
    cost = 112 - 20*a - 16*b - 16*c - 9*d
    if c and value <= 100:
        rows.append(((a,b,c,d),value,cost))
best = min(row[2] for row in rows)
winners = [row for row in rows if row[2]==best]
assert best == 76
assert winners == [((1,0,1,0),95,76)]
print(winners,100-winners[0][1])
