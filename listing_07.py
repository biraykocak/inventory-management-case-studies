# Update demand size and interarrival estimates.
size, interval = 4.68, 2.72
old_forecast = size / interval
size = .2 * 12 + .8 * size
interval = .2 * 6 + .8 * interval
assert abs(size-6.144) < 1e-9
assert abs(interval-3.376) < 1e-9
forecast = size / interval
print(old_forecast, size, interval,
      forecast, .9*size/interval)
