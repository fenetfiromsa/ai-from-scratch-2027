import numpy as np 
u = np.array([2, 3, 4])
v = np.array([10, 20, 30])
ele = u * v
dotpro = np.dot(u, v)
a = np.arange(1, 7).reshape(2, 3)
b = np.arange(1, 13).reshape(3, 4)
x = np.random.rand(5, 3)
w = np.random.rand(2, 3)
output = x @ w . T
multi = a @ b
# print(output)
# print(output.shape)
# print(a)
# print(b)
# print(multi)
# print(multi.shape)
# print(ele)
# print(dotpro)

def linear_layer(x: np.ndarray, w: np.ndarray, b: np.ndarray) -> np.ndarray:
    return x @ w + b 
o = np.arange(12).reshape(4, 3)
p = np.arange(6).reshape(3, 2)
b = np.arange(2).reshape(2, )
layered = linear_layer(o, p,b)
print(layered)
assert layered.shape == (4, 2)
assert output.shape == (5, 2)
print("All Day 10 assertions passed!")
