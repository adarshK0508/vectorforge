class VecStore:
    def __init__(self, dim):
        self.dim=dim
        self.vectors={}

    def add(self, key, vec):
        if(len(vec)!=self.dim):
            raise ValueError("dimension mismatch")
        if(key in self.vectors):
            raise ValueError("vector with same key already exists")
        self.vectors[key]=list(vec)

    def add_many(self, keys, vecs):
        if(len(keys)!=len(vecs)):
            raise ValueError("length of keys doesn't match lengths of vecs")
        for key, vec in zip(keys, vecs):
            if(len(vec)!=self.dim):
                raise ValueError("dimension mismatch")
            if(key in self.vectors):
                raise ValueError("vector with same key already exists")
        st=set()
        for key in keys:
            if(key in st):
                raise ValueError("duplicate keys found")
            st.add(key)
        for key, vec in zip(keys, vecs):
            self.add(key, vec)

    def get(self, key):
        if(key not in self.vectors):
            raise ValueError("no vector with required key found")
        return list(self.vectors[key])

    def __len__(self):
        return len(self.vectors)

if __name__=="__main__":
    st=VecStore(2)
    v=[3, 4]
    st.add("A", v)
    st.add("B", [5, 6])
    st.add("C", [22, 22])
    v[0]=11
    print(st.get("A"))
    print(len(st))
    print(st.dim)
    # print(st.get("D"))
    
