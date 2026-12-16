class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result=[]
        ds=[]
        def ss(idx,ds):
            if(idx>=len(nums)):
                result.append(ds.copy())
                return
            ds.append(nums[idx])
            ss(idx+1,ds)
            ds.pop()
            ss(idx+1,ds)
        ss(0,ds)
        return result