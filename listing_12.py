# Screen existing policies; do not reoptimize.
cap = 1017029.48
policies = [('legacy',1271287,.9976,.9977),
            ('segmented',1028339,.9928,.9988),
            ('optimized',904341,.9949,.9950)]
rows = []
for name, value, fill, critical in policies:
    flags = (value<=cap, fill>=.95,
             critical>=.998)
    rows.append((name,flags,all(flags)))
assert not any(row[2] for row in rows)
print(rows)
