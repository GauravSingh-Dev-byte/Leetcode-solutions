class Solution(object):
    def reverse(self, x):
        a=0
        if x<0:
            x=-x
            a=1
        y=0
        while x>0:
            t=x%10
            y=(y*10)+t
            x=x//10
        if a==1:
            y=-y
        if y < -2**31 or y > 2**31 - 1:
            return 0
        return y
        """
        :type x: int
        :rtype: int
        """
        