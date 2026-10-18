class Solution(object):
    def isAnagram(self, s, t):
        d1={}
        for x in s:
            d1[x]=d1.get(x,0)+1
        d2={}
        for x in t:
            d2[x]=d2.get(x,0)+1
        if d1==d2:
            return True
        return False
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        