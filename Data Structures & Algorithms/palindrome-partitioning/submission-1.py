class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path,res=[],[]
        def dfs(str1:str,idx:int,path):
            if(len(str1)==0):
                res.append(path.copy())
            for i in range(len(str1)):
                sub=str1[:i+1]
                if self.isPali(sub,0,len(str1[:i+1])-1):
                    path.append(sub)
                    dfs(str1[i+1:],idx+1,path)
                    path.pop()
        dfs(s,0,path)
        return res


        
    def isPali(self, s, l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l, r = l + 1, r - 1
        return True