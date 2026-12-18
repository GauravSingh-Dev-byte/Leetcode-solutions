class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        x=max(candies)
        ret=[]
        for a in candies:
            if a+extraCandies>=x:
                ret.append(True)
            else:
                ret.append(False)
        return ret
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        