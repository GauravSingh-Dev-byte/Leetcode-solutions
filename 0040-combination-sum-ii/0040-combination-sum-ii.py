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
        self.ret(candidates,target-candidates[i],i+1,l,x)
        #BACKTRACKING
        l.pop()
        #EXCLUDING THE ELEMENT AT i-
        while(i<len(candidates)-1 and candidates[i+1]==candidates[i]):
            i+=1
        self.ret(candidates,target,i+1,l,x)

    def combinationSum2(self, candidates, target):
        candidates.sort()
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
        