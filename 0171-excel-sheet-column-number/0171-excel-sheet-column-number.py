class Solution(object):
    def titleToNumber(self, columnTitle):
        x=0
        for y in columnTitle:
            x=(x*26)+(ord(y)-64)
        return x
        """
        :type columnTitle: str
        :rtype: int
        """
        