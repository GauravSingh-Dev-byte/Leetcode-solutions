class Solution(object):
    def findMissingAndRepeatedValues(self, grid):
        d={}
        ret=[]
        asum=0
        s=set()
        for x in grid:
            for y in x:
                asum+=y
                s.add(y)
        ssum=sum(s)
        ret.append(asum-ssum)
        esum=sum(range(1,(len(grid)*len(grid))+1))
        ret.append(esum-ssum)
        return ret

        
                
            
        """
        :type grid: List[List[int]]
        :rtype: List[int]
        """
        