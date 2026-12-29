import numpy as np

def dot_prod(a, b):
    if len(a)!=len(b):
        raise ValueError(f"dimension mismatch: {len(a)} vs {len(b)}")
    ans=0
    for i in range(len(a)):
        ans+=a[i]*b[i]
    return ans

def mag(a):
    ans=0
    for i in range(len(a)):
        ans+=a[i]**2
    return ans**0.5

def euclidean_dis(a, b):
    if len(a)!=len(b):
        raise ValueError(f"dimension mismatch: {len(a)} vs {len(b)}")
    ans=0
    for i in range(len(a)):
        ans+=(a[i]-b[i])**2
    return ans**0.5

def cos_sim(a, b):
    if len(a)!=len(b):
        raise ValueError(f"dimension mismatch: {len(a)} vs {len(b)}")
    mga=mag(a)
    mgb=mag(b)
    if mga==0 or mgb==0:
        raise ValueError("magnitude is zero")
    return dot_prod(a, b)/(mga * mgb)

def dot_many(M, q):
    return M@q

def euclidean_many(M, q):
    M=M-q
    M=M**2
    return np.sqrt(M.sum(axis=1))

def cos_many(M, q):
    Md=M@q
    Me=euclidean_many(M, 0)
    qe=mag(q)
    if(qe==0):
        raise ValueError("query has zero magnitude")
    bad=(Me==0)
    Me[bad]=1
    sco=Md/(Me*qe)
    sco[bad]=-1
    return sco


if __name__=="__main__":
    M=np.array([[6, 8], [4, 3], [0, 5], [0, 0]])
    q=np.array([3, 4])
    print(dot_many(M, q))
    print(euclidean_many(M, q))
    print(cos_many(M, q))