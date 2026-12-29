import numpy as np
from metrics import euclidean_dis, dot_prod, cos_sim, euclidean_many, dot_many, cos_many
from vector_store import VecStore

def search_slow(vectordb, query, k, metric="euc"):
    results=[]
    rev=1
    if(k<1):
        raise ValueError("k is less than 1")
    if(metric != "euc" and metric != "cos" and metric != "dot"):
        raise ValueError("not a valid metric")
    for key, vec in vectordb.vectors.items():
        if(metric=="euc"):
            rev=0
            score=euclidean_dis(vec, query)
        elif(metric=="cos"):
            score=cos_sim(vec, query)
        else:
            score=dot_prod(vec, query)
        results.append((key, score))
    results.sort(key = lambda pair:pair[1], reverse=rev)
    return results[:k]

def search(store, query, k, metric="euc"):
    if(k<1):
        raise ValueError("k is less than 1")
    if(metric != "euc" and metric != "cos" and metric != "dot"):
        raise ValueError("not a valid metric")
    if(store.dim != len(query)):
        raise ValueError("dimension mismatch")
    if(len(store)==0):
        return []
    query=np.array(query, dtype=np.float32)
    key, M = store.matrix()

    if(metric=="euc"):
        sco=euclidean_many(M, query)
        ord=np.argsort(sco)
    elif(metric=="cos"):
        sco=cos_many(M, query)
        ord=np.argsort(-sco)
    else:
        sco=dot_many(M, query)
        ord=np.argsort(-sco)
    res=[]
    for i in ord[:k]:
        res.append((key[i], sco[i]))
    return res
    

if __name__=="__main__":
    keys=["A", "B", "C"]
    vecs=[[6, 8], [4, 3], [0, 5]]
    vectordb=VecStore(2)
    vectordb.add_many(keys, vecs)
    for metric in ["euc", "cos", "dot"]:
        print(metric, search(vectordb, [3, 4], 2, metric))
        print("slow", search_slow(vectordb, [3, 4], 2, metric))
    vectordb.add("D", [3, 4])
    print(search(vectordb, [3, 4], 1))