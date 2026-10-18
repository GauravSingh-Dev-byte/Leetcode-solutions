class Solution(object):
    def addDigits(self, num):
        if len(str(num))==1:
            return num
        x=str(num)
        while len(x)>1:
            a=0
            for b in x:
                a+=int(b)
            x=str(a)
        return a
        """
        :type num: int
        :rtype: int
        """
        