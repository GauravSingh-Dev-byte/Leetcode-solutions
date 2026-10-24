class Solution(object):
    def ret(self,candidates,target,i,l,x):
        #BASE CASES-
        if target == 0:
            x.append(l[:])
            return
        if target < 0 or i == len(candidates):
            return
        
        #INCLUDING THE ELEMENT AT POSITION i-
        l.append(candidates[i])
        self.ret(candidates,target-candidates[i],i,l,x)
        #BACKTRACKING
        l.pop()
        #EXCLUDING THE ELEMENT AT i-
        self.ret(candidates,target,i+1,l,x)

    def combinationSum(self, candidates, target):
        i=0
        l=[]
        x=[]
        #FUNCTION CALL-
        self.ret(candidates,target,i,l,x)
        return x
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        