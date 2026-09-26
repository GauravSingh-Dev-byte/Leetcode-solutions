class Solution(object):
    def lengthOfLongestSubstring(self, s):
        d={}
        l=0
        m=0
        for x in range(len(s)):
            
            if s[x] in d:
                l=max(l,d[s[x]]+1)
            d[s[x]]=x
            m=max(m,x-l+1)

        return m
        """
        :type s: str
        :rtype: int
        """
        