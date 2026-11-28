# Rank items by annual consumption value.
records = [('M01',1200,50), ('M02',800,40),
           ('M03',1000,15), ('M04',500,20),
           ('M05',6000,5), ('M06',300,10)]
ranking = []
for sku, units, price in records:
    ranking.append((sku, units * price))
ranking.sort(key=lambda row: (-row[1], row[0]))
total = sum(value for sku, value in ranking)
prior = 0
results = []
for sku, value in ranking:
    share = prior / total
    if share < .8:
        label = 'A'
    elif share < .95:
        label = 'B'
    else:
        label = 'C'
    results.append((sku, value, label))
    prior += value
assert total == 150000 and prior == total
assert [row[0] for row in results] == [
    'M01','M02','M05','M03','M04','M06']
print(results)
