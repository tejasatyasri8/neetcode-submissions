class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        result=[]
        n=len(edges)
        parent=list(range(n+1))
        rank=[0]*(n+1)
        def find_parent(u):
            if(parent[u]==u):
                return u
            parent[u]=find_parent(parent[u])
            return parent[u]
        for i in range(n):
            u=edges[i][0]
            v=edges[i][1]
            pu=find_parent(u)
            pv=find_parent(v)
            if pu==pv:
                result.append(edges[i])
            
            if(rank[pu]>=rank[pv]):
                parent[pv]=pu
                if(rank[pu]==rank[pv]):
                    rank[pu]+=1
            else:
                parent[pu]=pv
        return result[-1]
