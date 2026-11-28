from pathlib import Path
import hashlib, json, subprocess, sys, math
ROOT = Path(__file__).resolve().parent
for line in (ROOT / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
    digest, name = line.split('  ', 1)
    if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
        raise SystemExit('Hash mismatch: ' + name)
for p in sorted((ROOT / 'python').glob('listing_*.py')):
    subprocess.run([sys.executable, str(p)], check=True, capture_output=True, timeout=60)
assert len(list((ROOT / 'python').glob('listing_*.py'))) == 15
p = ROOT / 'mini_portfolio/run_csv.py'
r = json.loads(subprocess.check_output([sys.executable, str(p)], text=True, timeout=60))
assert (r['combinations'], r['feasible'], r['optima']) == (1024, 618, 1)
assert r['selected'] == {'A':12,'B':12,'C':10,'D':8,'E':13,'F':8,'G':5,'H':12,'I':7,'J':11}
for group, key, expected in [('calibration','cost_usd',133.34),('calibration','average_value_usd',546.8),('calibration','overall_fill',0.996),('calibration','critical_fill',0.9878048780487805),('holdout','critical_fill',0.9137931034482759)]:
    assert math.isclose(r[group][key], expected, rel_tol=1e-9)
print('PASS: file hashes, 15 Python examples, miniature baseline')
