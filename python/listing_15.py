from itertools import product
# Enumerate all low/high policy combinations.
options = [[(10,35),(40,15)],
           [(10,30),(35,14)],
           [(10,27),(35,11)],
           [(10,20),(30,11)]]
feasible = []
for flags in product([0,1],repeat=4):
    chosen = [menu[flag] for menu,flag
              in zip(options,flags)]
    value = sum(row[0] for row in chosen)
    cost = sum(row[1] for row in chosen)
    if value <= 100:
        feasible.append((flags,value,cost))
best = min(row[2] for row in feasible)
print([row for row in feasible if row[2]==best])
