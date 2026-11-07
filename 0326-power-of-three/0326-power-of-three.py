class Solution(object):
    def isPowerOfThree(self, n):
        if n==1:
            return True
        x=3
        while x <= n:
            if x==n:
                return True
            x*=3
        return False
        """
        :type n: int
        :rtype: bool
        """
        