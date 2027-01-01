import numpy as np
#task one 
data =  np.array([
    [80, 2, 4_500_000],
    [120, 3, 7_200_000],
    [200, 4, 12_000_000],
    [65, 1, 3_800_000],
    [150, 3, 9_000_000]
    
], dtype=float)

mea = data.mean(axis =0)
vari = data.var(axis=0)
sdev = data.std(axis=0)
print(mea)
print(vari)
print(sdev)

# task two

def min_max_scale(x: np.ndarray) -> np.ndarray:
    mini = x.min(axis=0)
    maxi = x.max(axis =0)
    form = (x - mini) / (maxi - mini)
    return form
def standardize(x: np.ndarray) -> np.ndarray:
    means = x.mean(axis = 0)
    sdevs = x.std(axis = 0)
    formi = (x- means) / sdevs
    return formi
scaled = min_max_scale(data)
z_data = standardize(data)

assert np.isclose(scaled.min(axis=0), 0.0).all()
assert np.isclose(scaled.max(axis=0), 1.0).all()
assert np.allclose(z_data.mean(axis=0), 0.0)
assert np.allclose(z_data.std(axis=0), 1.0)


#task three
np.random.seed(42)
mat = np.random.randn(3, 2) * 0.01
randi = np.random.randint(1, 101, size = 10)
print("Initialized weights:\n", mat)
print("Random ints:", randi)
print("All Day 12 assertions passed!")

    