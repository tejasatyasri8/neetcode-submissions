class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj_list={}
        for i in range(len(prerequisites)):
            if(prerequisites[i][1] not in adj_list):
                adj_list[prerequisites[i][1]]=[]    
            adj_list[prerequisites[i][1]].append(prerequisites[i][0])
        visited=[0]*numCourses
        result=[]
        def dfs(node):
            if(visited[node]==1):
                return False
            if(visited[node]==2):
                return True
            visited[node]=1
            if node in adj_list:
                for nei in adj_list[node]:
                    if not dfs(nei):
                        return False

            visited[node]=2
            result.append(node)
            return True
        for i in range(numCourses):
            if not visited[i]:
                if not dfs(i):
                    return []
        return result[::-1]
            

            