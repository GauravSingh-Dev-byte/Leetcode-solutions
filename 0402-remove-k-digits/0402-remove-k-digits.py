class Solution(object):
    def removeKdigits(self, num, k):
        x=[num[0]]
        for a in num[1:]:
            while(k>0 and len(x)!=0 and x[-1]>a):
                x.pop()
                k-=1
            x.append(a)
        while(k>0):
            x.pop()
            k-=1
        s=0
        for a in x:
            s=(s*10)+int(a)
        return str(s)
        """
        :type num: str
        :type k: int
        :rtype: str
        """
        