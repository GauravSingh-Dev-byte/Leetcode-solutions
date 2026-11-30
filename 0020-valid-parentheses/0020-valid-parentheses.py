class Solution(object):
    def isValid(self, s):
        pairs = {
            ')': '(',
            ']': '[',
            '}': '{'
        }
        x=[]
        for y in s:
            if(y=="(" or y=="{" or y=="["):
                x.append(y)
            else:
                try:
                    if x[-1]!=pairs[y]:
                        return False
                    else:
                        x.pop()
                except IndexError:
                    return False
        if len(x)==0:
            return True
        return False
        """
        :type s: str
        :rtype: bool
        """
        