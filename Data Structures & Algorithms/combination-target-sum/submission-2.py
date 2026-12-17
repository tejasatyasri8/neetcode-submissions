class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result=[]
        ds=[]
        def ss(idx,ds,sum1):
            if(sum1==target):
                result.append(ds.copy())
                return
            if(idx==len(nums)):
                return
            if (sum1<target and nums[idx]<=target-sum1):
                ds.append(nums[idx])
                sum1+=nums[idx]
                ss(idx,ds,sum1)
                ds.pop()
                sum1-=nums[idx]
            ss(idx+1,ds,sum1)
        ss(0, ds, 0)
        return result
