from metrics import euclidean_dis, dot_prod, cos_sim
from vector_store import VecStore

def search(vectordb, query, k, metric="euc"):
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

if __name__=="__main__":
    keys=["A", "B", "C"]
    vecs=[[6, 8], [4, 3], [0, 5]]
    vectordb=VecStore(2)
    vectordb.add_many(keys, vecs)
    print(search(vectordb, [3, 4], 100, "cos"))