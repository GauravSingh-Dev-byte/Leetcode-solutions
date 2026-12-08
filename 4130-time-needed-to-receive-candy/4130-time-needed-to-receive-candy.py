class Solution(object):
    def candyDistribution(self, numAdults, numChildren):
        if(numAdults<=4 and numChildren<=7):
            return 0
        t=0
        while(numChildren>0):
            n=8
            if numAdults>4:
                numAdults-=4
            else:
                n+=(4-numAdults)
                numAdults=0
            if numChildren+1>n:
                numChildren-=n
            else:
                return t
            t+=5
        return t
        """
        :type numAdults: int
        :type numChildren: int
        :rtype: int
        """
        