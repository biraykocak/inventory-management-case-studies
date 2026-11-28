from math import ceil
# Receive, serve demand, then place an order.
for start in [8,12,20]:
    stock = start
    pipeline = served = received = 0
    placed = cost = 0
    for demand in [8,14,7,19,9,16]:
        received += pipeline
        stock += pipeline
        filled = min(stock, demand)
        stock -= filled
        served += filled
        pipeline = 0
        if stock < 15:
            gap = max(15 - stock, 10)
            pipeline = 5 * ceil(gap / 5)
        placed += pipeline
        cost += (.3*stock + 7*(pipeline>0)
                 + 9*(demand-filled))
    assert start + received == served + stock
    assert placed == received + pipeline
    print(start, served, 73-served, stock,
          pipeline, round(cost,2))
