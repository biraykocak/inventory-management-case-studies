# Fill the tail from largest loss downward.
losses = [0,750,2000]
probabilities = [.78,.20,.02]
tail = remaining = .05
weighted = 0.0
scenarios = sorted(zip(losses,probabilities),
                   reverse=True)
for loss, probability in scenarios:
    used = min(remaining, probability)
    weighted += used * loss
    remaining -= used
    if remaining <= 1e-12:
        break
assert abs(sum(probabilities)-1)<1e-12
assert remaining <= 1e-12
print(round(weighted/tail,2))
