class Solution(object):
    def isPowerOfThree(self, n):
        if n==1:        #edge case
            return True
        x=3
        while x <= n:       #Core Logic
            if x==n:
                return True
            x*=3
        return False
        """
        :type n: int
        :rtype: bool
        """
        