# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        s=0
        e=n
        m=(s+e)//2
        x=n
        while (e>=s):
        
            if isBadVersion(m):
                x=min(x,m)
                e=m-1
            else:
                s=m+1
            m=(s+e)//2

        return x
        """
        :type n: int
        :rtype: int
        """
        