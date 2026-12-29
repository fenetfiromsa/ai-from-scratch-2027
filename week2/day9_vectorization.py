import numpy as np 
import time
a = np.random.rand(1000000)
b = np.random.rand(1000000)
start = time.perf_counter()
total = 0
for i in range(1000000):
    
    multi = a[i] * b[i]
    total+=multi
end = time.perf_counter()
elapsed = end - start
tstart = time.perf_counter()    
fastest= np.sum(a * b)
tend = time.perf_counter()
selapsed = tend - tstart
thefaster = elapsed/selapsed

x = np.arange(12).reshape(4, 3)
bias = np.array([10, 20, 30]).reshape(3,)
biased = x + bias
col_mean = x.mean(axis = 0)
centeredx = x-col_mean
row_mean = x.mean(axis = 1).reshape(4,1)
sub = x - row_mean
print(biased)
print(x)
print(bias)


print(elapsed)
print(selapsed)
print(thefaster)

