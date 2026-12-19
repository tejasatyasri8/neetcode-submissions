class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # res=set()
        # ds=[]
        candidates.sort()
        # def cs2(idx,target,ds):
        #     if target==0:
        #         res.add(tuple(ds.copy()))
        #         return
        #     if idx==len(candidates) or target<0:
        #         return
        #     ds.append(candidates[idx])
        #     cs2(idx+1,target-candidates[idx],ds)
        #     ds.pop()
        #     cs2(idx+1,target,ds)
        # cs2(0,target,ds)
        # return [list(x) for x in res]
        res=[]
        ds=[]
        def cc2(idx,target,ds):
            if target==0:
                res.append(ds.copy())
                return
            if idx==len(candidates):
                return
            for i in range(idx,len(candidates)):
                if(i>idx and candidates[i]==candidates[i-1]):
                    continue
                if target<candidates[i]:
                    break
                target-=candidates[i]
                ds.append(candidates[i])
                cc2(i+1,target,ds)
                target+=candidates[i]
                ds.pop()
        cc2(0,target,ds)
        return res
                

                    







