# Allocate the shared pool to two regions.
rows = []
for north in range(14):
    south = 13 - north
    north_lost = (max(4-north,0)
                  + max(8-north,0))/2
    south_lost = (max(3-south,0)
                  + max(9-south,0))/2
    cost = 10*north_lost + 15*south_lost
    rows.append((north, south, 1-north_lost/6,
                 1-south_lost/6, cost))
feasible = [row for row in rows
            if min(row[2:4]) >= .8]
assert len(feasible) == 1
assert feasible[0][:2] == (6,7)
print(feasible, 27.5-feasible[0][-1])
