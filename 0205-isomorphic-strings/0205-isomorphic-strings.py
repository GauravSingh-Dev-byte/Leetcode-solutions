class Solution(object):
    def isIsomorphic(self, s, t):
        if len(s)!=len(t):      #obvious mismatch
            return False
        d={}
        d1={}
        for i in range(len(s)):
            if d.get(s[i],t[i])!=t[i]:      #checking if mapping of 's' in 't' differs
                return False
            if d1.get(t[i],s[i])!=s[i]:     #checking if mapping of 't' in 's' differs
                return False
            d1[t[i]]=s[i]                   #mapping 's' elements to 't'
            d[s[i]]=t[i]                    #mapping 't' elements to 's'
        return True
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        