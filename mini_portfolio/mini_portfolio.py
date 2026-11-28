"""Original synthetic 10-SKU teaching example; standard library only."""
from itertools import product
from fractions import Fraction
from math import ceil

# ID, unit value, critical flag, eight weeks of demand.
DATA = [
 ('A', 10, True,  [4,7,5,8,4,7,9,3]),
 ('B', 15, True,  [5,3,9,5,7,6,4,10]),
 ('C', 8, False,  [2,6,4,3,8,5,3,6]),
 ('D', 20, False, [3,5,2,6,4,7,3,5]),
 ('E', 12, False, [7,4,6,10,5,4,8,6]),
 ('F', 6, False,  [4,2,6,5,3,5,7,2]),
 ('G', 18, True,  [3,7,4,6,5,8,4,7]),
 ('H', 9, False,  [8,5,7,3,6,8,10,5]),
 ('I', 11, False, [1,5,3,2,6,4,2,7]),
 ('J', 7, False,  [4,8,3,7,5,9,4,6]),
]


def replay(demand, target, unit_value, on_hand, pipeline=0):
    rows = []
    for requested in demand:
        opening, received = on_hand, pipeline
        available = opening + received
        served = min(available, requested)
        lost = requested - served
        on_hand = available - served
        # Review after demand, arrival before next week's demand.
        pipeline = max(0, target - on_hand)
        value = unit_value * on_hand
        # Costs in cents: 1% of ending value, $2/order, $8/lost unit.
        cost = value + 200 * (pipeline > 0) + 800 * lost
        assert opening + received == served + on_hand
        assert requested == served + lost
        rows.append((requested, served, value, cost, pipeline))
    return rows, (on_hand, pipeline)


def metrics(rows):
    return tuple(sum(r[j] for r in rows) for j in range(4))


def solve():
    menu = []
    for name, value, critical, demand in DATA:
        # No holdout values used to set target or opening stock.
        mean = Fraction(sum(demand[:5]), 5)
        low, high = ceil(mean), ceil(2 * mean)
        opening = ceil(2 * mean)
        choices = []
        for target in (low, high):
            history, end_state = replay(demand[:5], target, value, opening)
            choices.append((target, metrics(history), end_state))
        menu.append(choices)
    total_demand = sum(sum(d[:5]) for _, _, _, d in DATA)
    critical_demand = sum(sum(d[:5]) for _, _, c, d in DATA if c)
    # Bound total ending value over 5 weeks, not initial value.
    high_value = sum(choices[1][1][2] for choices in menu)
    cap = Fraction(9,10)*high_value
    feasible = []
    for bits in product((0,1), repeat=len(DATA)):
        rows = [choices[b][1] for choices,b in zip(menu,bits)]
        served = sum(r[1] for r in rows)
        crit_served = sum(r[1] for r, item in zip(rows,DATA) if item[2])
        value = sum(r[2] for r in rows)
        cost = sum(r[3] for r in rows)
        if value <= cap and 100*served >= 90*total_demand and 100*crit_served >= 95*critical_demand:
            feasible.append((cost, bits, value, served, crit_served))
    assert feasible, 'No feasible policy'
    best = min(r[0] for r in feasible)
    optima = [r for r in feasible if r[0] == best]
    selected = min(optima, key=lambda r:r[1])
    hold = []
    for item, choices, b in zip(DATA,menu,selected[1]):
        _, value, _, demand = item
        target, _, state = choices[b]
        rows, _ = replay(demand[5:],target,value,*state)
        hold.append(metrics(rows))
    return menu, cap, total_demand, critical_demand, feasible, optima, selected, hold

if __name__ == '__main__':
    menu, cap, demand, crit, feasible, optima, selected, hold = solve()
    print('Cap, sum of five end values:', cap)
    print('Calibration demands:', demand, crit)
    print('Feasible:', len(feasible), 'optima:', len(optima))
    print('Selected:', selected)
    for item, choices in zip(DATA,menu):
        print(item[0], choices)
    print('Holdout totals:', [sum(r[j] for r in hold) for j in range(4)])
    print('Holdout critical:', [sum(r[j] for r,item in zip(hold,DATA) if item[2]) for j in range(2)])
