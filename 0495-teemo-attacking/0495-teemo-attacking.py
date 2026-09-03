class Solution(object):
    def findPoisonedDuration(self, timeSeries, duration):
        p,d=timeSeries[0],0
        for x in timeSeries[1:]:
            if x-p>=duration:
                d+=duration
            else:
                d+=x-p
            p=x
        d+=duration
        return d
        """
        :type timeSeries: List[int]
        :type duration: int
        :rtype: int
        """
        