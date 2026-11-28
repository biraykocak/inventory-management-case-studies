# Track profit, waste and waste probability.
rows = []
for quantity in [40,50,60,70]:
    expected_profit = 0
    expected_waste = 0
    waste_probability = 0
    for demand, probability in [(30,.25),
                                  (50,.5),
                                  (70,.25)]:
        sold = min(quantity, demand)
        markdown = min(quantity-sold, 5)
        waste = quantity - sold - markdown
        assert quantity == sold + markdown + waste
        profit = (7*sold + 2*markdown
                  - 3*quantity - .5*waste)
        expected_profit += probability * profit
        expected_waste += probability * waste
        waste_probability += (
            probability * (waste > 0))
    rows.append((quantity, expected_profit,
                 expected_waste,
                 waste_probability))
feasible = [row for row in rows if row[2] <= 3]
best = max(feasible, key=lambda row: row[1])
assert best[0] == 40
print(rows, best)
