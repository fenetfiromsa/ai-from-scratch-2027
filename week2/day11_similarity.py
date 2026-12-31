import numpy as np
def euclidean_distance(u: np.ndarray, v: np.ndarray) -> float:
    return np.sqrt( np.sum((u - v ) **2))

def cosine_similarity(u: np.ndarray, v: np.ndarray) -> float:
    pro = np.dot(u, v)
    normu = np.sqrt(np.sum(u ** 2))
    normv = np.sqrt(np.sum(v ** 2))
    return float(pro / (normu * normv + 1e-8))
u = np.array([12, 20, 21, 22, 23, 24])
v = np.array([12, 13, 14, 15, 16, 17])
query = np.array([0.9, 0.1, 0.8])
profiles = {
    "User_A": np.array([0.85, 0.05, 0.90]),
    "User_B": np.array([0.10, 0.95, 0.20]),
    "User_C": np.array([0.50, 0.50, 0.50]),
}
rank = []
for name, vec in profiles.items():
    siml = cosine_similarity(query, vec)
    rank.append((siml, name))
rank = sorted(rank, reverse= True)
print(rank)
print(cosine_similarity(u, v))
print(euclidean_distance(u, v))
assert np.isclose(euclidean_distance(u, v), np.linalg.norm(u - v))
assert np.isclose(cosine_similarity(np.array([1, 0]), np.array([0, 1])), 0.0) 