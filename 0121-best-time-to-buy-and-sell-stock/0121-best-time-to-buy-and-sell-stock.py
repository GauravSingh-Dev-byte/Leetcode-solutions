class Solution(object):
    def maxProfit(self, prices):
        d=0
        m=prices[0]
        for i in prices:
            if i < m:
                m=i
            elif d<i-m:
                d=i-m
        return d

        """
        :type prices: List[int]
        :rtype: int
        """
        