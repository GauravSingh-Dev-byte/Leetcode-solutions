class Solution(object):
    def isIsomorphic(self, s, t):
        if len(s)!=len(t):
            return False
        d={}
        d1={}
        for i in range(len(s)):
            if d.get(s[i],t[i])!=t[i]:
                return False
            if d1.get(t[i],s[i])!=s[i]:
                return False
            d1[t[i]]=s[i]
            d[s[i]]=t[i]
        return True
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        