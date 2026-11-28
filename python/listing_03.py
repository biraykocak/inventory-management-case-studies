from math import sqrt, ceil
# Independent demand and lead-time components.
variance = 5 * 6**2 + 20**2 * 1.5**2
points = []
for z_score in (1.645, 2.054):
    point = ceil(100 + z_score * sqrt(variance))
    points.append(point)
assert variance == 1080
assert points == [155,168]
extra_value = (points[1] - points[0]) * 45
print(points, extra_value, extra_value * .22)
