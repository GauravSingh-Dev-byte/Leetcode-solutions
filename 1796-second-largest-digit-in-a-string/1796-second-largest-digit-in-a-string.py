class Solution(object):
    def secondHighest(self, s):
        p,q=-1,-1
        for x in s:
            o=ord(x)
            if o>=48 and o<=57:
                b=int(chr(o))
                if b>p:
                    q=p
                    p=b
                elif b>q and b<p:
                    q=b
        if q<p:
            return q
        return -1
        """
        :type s: str
        :rtype: int
        """
        