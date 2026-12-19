class Solution(object):
    def isPrefixString(self, s, words):
        x=""
        for a in words:
            x+=a
            if x==s:
                return True
        return False
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        