class Solution(object):
    def trailingZeroes(self, n):
        x=0
        i=5
        while n//i >= 1:
            x=x+(n//i)
            i*=5
        return x
        """
        :type n: int
        :rtype: int
        """
        