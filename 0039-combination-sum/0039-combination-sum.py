class Solution(object):
    def ret(self,candidates,target,i,l,x):
        if target == 0:
            x.append(l[:])
            return
        if target < 0 or i == len(candidates):
            return
        l.append(candidates[i])
        self.ret(candidates,target-candidates[i],i,l,x)
        l.pop()
        self.ret(candidates,target,i+1,l,x)

    def combinationSum(self, candidates, target):
        i=0
        l=[]
        x=[]
        self.ret(candidates,target,i,l,x)
        return x
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        