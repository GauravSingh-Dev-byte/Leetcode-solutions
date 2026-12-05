class Solution(object):
    def firstMatchingIndex(self, s):
        n=len(s)-1
        for a in range((len(s)//2)+1):
            if s[a]==s[n-a]:
                return a
        return -1
        """
        :type s: str
        :rtype: int
        """
        