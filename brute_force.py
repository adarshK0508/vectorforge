from metrics import euclidean_dis, dot_prod, cos_sim

vectordb = {"A":[6, 8], "B": [4, 3], "C": [0, 5]}

def search(vectordb, query, k, metric="euc"):
    results=[]
    rev=1
    if(k<1):
        raise ValueError("k is less than 1")
    if(metric != "euc" and metric != "cos" and metric != "dot"):
        raise ValueError("not a valid metric")
    for key, vec in vectordb.items():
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
    print(search(vectordb, [3, 4], 100, "cos"))