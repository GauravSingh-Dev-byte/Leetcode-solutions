# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        x=0
        s=0
        e=n
        m=(s+e)//2
        while(s<=e):
            if isBadVersion(m):
                e=m-1
                x=m
            else:
                s=m+1
            m=(s+e)//2
        return x
        """
        :type n: int
        :rtype: int
        """
        