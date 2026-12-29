import numpy as np
oned = np.array([23,33,44,55,66,77])
twod = np.arange(12).reshape(3,4)
threed = np.zeros((2,3,4))
ones = np.ones((2, 3, 4))
m = np.arange(12).reshape(4,3)
print(twod.shape)
print(twod.ndim)
print(twod.dtype)
print(twod.size)
print(twod[1,2])
print(twod[:,2])
print(twod[1,:])
print(twod[:,:])
print(twod[:2,:2])
print(twod[twod >5])
scoreo = m.mean(axis = 1)
scorez = m.mean(axis = 0)
col_vector = scoreo.reshape(-1, 1)
print("student averages (2d col):", col_vector.shape)
print("Exam averages:", scorez)
assert twod.shape == (3, 4)
assert col_vector.shape == (4, 1)
assert scorez.shape == (3,)
print("All Day 8 assertions passed!")







