copy bug fixed in vector_store.py
if duplicate key found, i raise warning instead of adding it
every vector is checked twice, once in add_many and again in add

ok so cosine similarity is slowest in brute search damn, then euclidean and then dotproduct