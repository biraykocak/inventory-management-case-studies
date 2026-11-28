# Enumerate lots at both price levels.
annual_demand, order_fee, rate = 12000,75,.25
rows = []
for quantity in range(100,1201,100):
    price = 24 if quantity < 1000 else 23.8
    purchases = annual_demand * price
    orders = annual_demand*order_fee/quantity
    holding = rate*price*quantity/2
    total = purchases + orders + holding
    rows.append((quantity, total))
best = min(row[1] for row in rows)
print([row for row in rows
       if abs(row[1]-best)<1e-8])
