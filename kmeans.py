import numpy as np
from metrics import euclidean_many

def assign(X, C):
    dists=np.stack([euclidean_many(X, c) for c in C], axis=1)
    return np.argmin(dists, axis=1)

def kmeans(X, nclusters, maxi=20, seed=42):
    rng=np.random.default_rng(seed)
    start=rng.choice(len(X), nclusters, replace=False)
    C=X[start].astype(np.float32)
    labels=None
    for i in range(maxi):
        nlab=assign(X, C)
        if(np.array_equal(labels, nlab)):
            break
        else:
            labels=nlab
            for j in range(nclusters):
                mem=X[labels==j]
                if len(mem)>0:
                    C[j]=mem.mean(axis=0)

    return C, assign(X, C)

if __name__=="__main__":
    X=np.array([[1, 1], [2, 1], [8, 8], [9, 8]])
    C, labels=kmeans(X, 2)
    print(C)
    print(labels)
