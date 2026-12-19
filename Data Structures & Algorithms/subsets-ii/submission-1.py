class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans=[]
        ds=[]
        def ss2(ind,ds):
            ans.append(ds.copy())
            if(ind==len(nums)):
                return
            for i in range(ind,len(nums)):
                
                if(i>ind and nums[i]==nums[i-1]):
                    continue
                
                ds.append(nums[i])
                ss2(i+1,ds)
                ds.pop()
        ss2(0,ds)
        return ans        