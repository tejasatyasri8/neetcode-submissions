"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        oldtonew={}
        q=deque([node])
        oldtonew[node]=Node(node.val)
        while(q):
            current=q.popleft()
            if current.neighbors:
                for nei in current.neighbors:
                    if nei not in oldtonew:
                        q.append(nei)
                        oldtonew[nei]=Node(nei.val)
                    oldtonew[current].neighbors.append(oldtonew[nei])
        return oldtonew[node]



        