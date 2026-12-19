class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        freq=[0 for _ in range(len(nums))]
        ds=[]
        ans=[]
        def permutation(ds,freq):
            if len(ds)==len(nums):
                ans.append(ds.copy())
                return
            for i in range(len(nums)):
                if not freq[i]:
                    freq[i]=1
                    ds.append(nums[i])
                    permutation(ds,freq)
                    ds.pop()
                    freq[i]=0
        permutation(ds,freq)
        return ans

