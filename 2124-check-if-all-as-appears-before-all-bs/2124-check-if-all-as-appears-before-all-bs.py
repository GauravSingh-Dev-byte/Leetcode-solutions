class Solution(object):
    def checkString(self, s):
        a=0
        for x in s:
            if x=="b":
                a=1
            if a==1 and x=="a":
                return False
        return True

        """
        :type s: str
        :rtype: bool
        """
        