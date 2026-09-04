class Solution(object):
    def findLHS(self, nums):
        d={}
        for x in nums:
            d[x]=d.get(x,0)+1
        mc=0
        for x in d:
            if x+1 in d:
                mc=max(mc,d[x]+d[x+1])            
        return mc
            
        """
        :type nums: List[int]
        :rtype: int
        """
        