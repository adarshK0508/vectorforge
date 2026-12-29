import numpy as np
import time
from vector_store import VecStore
from brute_force import search

rng=np.random.default_rng(42)
data=rng.random((10000, 128))
query=rng.random(128).tolist()

store=VecStore(128)
store.add_many(list(range(10000)), data.tolist())

search(store, query, 10)

for metric in ["euc", "cos", "dot"]:
    sta=time.perf_counter()
    for _ in range(100):
        search(store, query, 10, metric)
    dur=(time.perf_counter() - sta)/100
    print(metric, dur * 1000, "ms")