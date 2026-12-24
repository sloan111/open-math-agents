"""Independent implementation of Exoo & Kolokolnikov arXiv:2611.09000v2, Tables 1-2 and Appendix C."""
from collections import deque,Counter
def make():
    sigma=[0,3,1,2]
    for v in range(1,94):
        s=2*sigma[v]+2
        sigma.extend([s+1,s] if v in (4,5,10,12) else [s,s+1])
    def cycle(a):
        L=[a]
        while sigma[L[-1]]!=a:L.append(sigma[L[-1]])
        return L
    A=[cycle(i) for i in (94,95,96,97,110,111,112,113)]
    assert all(len(a)==12 for a in A) and len(set(sum(A,[])))==96
    edges=[(k+max(0,(v-2)//2),k+v) for k in [0,190] for v in range(1,190)]
    slots=[[(0,6),(0,1)],[(4,1),(7,0)],[(3,3),(3,4)],[(5,3),(6,10)],[(1,9),(7,7)],[(2,7),(6,9)],[(2,0),(5,4)],[(1,10),(4,6)]]
    for a,row in enumerate(slots):
        for b,s in row:
            edges.extend((A[a][i],190+A[b][(i+s)%12]) for i in range(12))
    return edges
def excise(E):
    order=[v for v in range(380) if v%190>=4];ix={v:i for i,v in enumerate(order)}
    joins=[(4,197),(5,196),(6,199),(7,198),(8,195),(9,194)]
    return [(ix[a],ix[b]) for a,b in E+joins if a in ix and b in ix]
def save(path,n,E):
    with open(path,'w') as f:
        print(n,len(E),file=f)
        for a,b in E:print(a,b,file=f)
def verify(n,E):
    G=[set() for i in range(n)]
    for a,b in E:
        assert 0<=a<n and 0<=b<n and a!=b and b not in G[a]
        G[a].add(b);G[b].add(a)
    assert all(len(r)==3 for r in G)
    def bfs(v,avoid=None):
        D=[n+1]*n;D[v]=0;q=deque([v])
        while q:
            u=q.popleft()
            for w in G[u]:
                if D[w]==n+1 and (u,w)!=avoid:
                    D[w]=D[u]+1;q.append(w)
        return D
    g=min(bfs(a,(a,b))[b]+1 for a,b in E)
    D=[bfs(i) for i in range(n)]
    print('n',n,'m',len(E),'girth',g,'bipartite',all((D[0][a]^D[0][b])&1 for a,b in E),'distances',Counter(d for i,row in enumerate(D) for d in row[:i]),'eccentricities',Counter(map(max,D)))
    return g
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        with open(sys.argv[1]) as f:
            rows=[list(map(int,line.split())) for line in f if line.strip() and not line.startswith('#')]
        n,m=rows.pop(0);assert len(rows)==m;verify(n,rows)
    else:
        E=make()
        for n,L in [(380,E),(372,excise(E))]:
            assert verify(n,L)==14;save('g%d.txt'%n,n,L)
