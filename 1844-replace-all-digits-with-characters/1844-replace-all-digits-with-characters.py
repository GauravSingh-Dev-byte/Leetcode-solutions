class Solution(object):
    def replaceDigits(self, s):
        s1=""
        for i in range(0,len(s)-1,+2):
            s1+=s[i]
            s1+=chr(ord(s[i]) + int(s[i+1]))
        
        if len(s)>len(s1):
            s1+=s[-1]
        return s1
        """
        :type s: str
        :rtype: str
        """
        