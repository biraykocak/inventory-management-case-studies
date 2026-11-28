# Compare frozen forecasting decisions.
actual = [22,28,38,14]
models = [('A',[19,29,32,16],4),
          ('B',[26,31,41,19],0)]
for name, forecast, buffer in models:
    shortage = excess = 0
    pairs = zip(actual, forecast)
    for demand, predicted in pairs:
        stock = predicted + buffer
        shortage += max(demand-stock,0)
        excess += max(stock-demand,0)
    print(name,shortage,excess,
          8*shortage+2*excess)
