class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res=[]
        path=""
        if (len(digits)==0):
            return res
        digitToChar = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }
        
        def dfs(idx,path):
            if(idx==len(digits)):
                res.append(path)
                return
            for ch in digitToChar[digits[idx]]:
                path+=ch
                dfs(idx+1,path)
                path=path[:-1]

        dfs(0,path)
        return res
        