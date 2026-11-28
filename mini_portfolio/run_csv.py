"""Load the editable miniature portfolio CSV and run the original solver."""
import argparse
import csv
import json
from pathlib import Path
import mini_portfolio as model


def load_data(path):
    with open(path, newline='', encoding='utf-8-sig') as stream:
        reader = csv.DictReader(stream)
        required = ['sku', 'unit_value', 'critical'] + [f'week_{i}' for i in range(1, 9)]
        if reader.fieldnames != required:
            raise ValueError('Unexpected CSV headers; use the supplied template.')
        records = []
        for row in reader:
            sku = row['sku'].strip()
            value = int(row['unit_value'])
            critical = int(row['critical'])
            demand = [int(row[f'week_{i}']) for i in range(1, 9)]
            if not sku or value <= 0 or critical not in (0, 1) or min(demand) < 0:
                raise ValueError(f'Invalid values for SKU {sku!r}.')
            records.append((sku, value, bool(critical), demand))
    if len(records) != 10 or len({r[0] for r in records}) != 10:
        raise ValueError('Use exactly 10 distinct SKU identifiers.')
    if not sum(sum(r[3][:5]) for r in records if r[2]):
        raise ValueError('Critical items require positive calibration demand.')
    return records


def run(path):
    original = model.DATA
    try:
        model.DATA = load_data(path)
        menu, cap, demand, crit, feasible, optima, selected, hold = model.solve()
        cost, bits, value, served, crit_served = selected
        demand_h, served_h, value_h, cost_h = [sum(r[j] for r in hold) for j in range(4)]
        cd, cs = [sum(r[j] for r, item in zip(hold, model.DATA) if item[2]) for j in range(2)]
        return {'combinations': 2**len(model.DATA), 'feasible': len(feasible), 'optima': len(optima),
                'selected': {item[0]: menu[i][bit][0] for i,(item,bit) in enumerate(zip(model.DATA,bits))},
                'calibration': {'cost_usd': cost/100, 'average_value_usd': value/5, 'overall_fill': served/demand, 'critical_fill': crit_served/crit, 'value_cap_usd':float(cap/5)},
                'holdout': {'cost_usd':cost_h/100,'average_value_usd':value_h/3,'overall_fill':served_h/demand_h if demand_h else None,'critical_fill':cs/cd if cd else None}}
    finally:
        model.DATA = original

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file', nargs='?', type=Path, default=Path(__file__).with_name('mini_portfolio_data.csv'))
    args = parser.parse_args()
    print(json.dumps(run(args.csv_file), indent=2))
