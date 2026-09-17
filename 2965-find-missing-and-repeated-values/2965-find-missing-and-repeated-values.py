class Solution(object):
    def findMissingAndRepeatedValues(self, grid):
        d={}
        ret=[]
        for x in grid:
            for y in x:
                d[y]=d.get(y,0)+1
        n=len(grid)
        for x in d:
            if d[x]==2:
                ret.append(x)
        for i in range(1,(n*n)+1):
            if d.get(i,0)==0:
                ret.append(i)
                return ret
            
        """
        :type grid: List[List[int]]
        :rtype: List[int]
        """
        