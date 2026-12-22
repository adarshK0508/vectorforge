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

if __name__=="__main__":
    print(dot_prod([1, 2], [3, 4, 5]))
    print(dot_prod([1, 2, 3], [4, 5]))
    print(cos_sim([0, 0], [3, 4]))